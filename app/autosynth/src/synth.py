import inspect
import sys
import types
from typing import Any

from . import globals as config
from . import format_utils as format
from .utils import (
	ImportDep,
	ModuleDep,
	find_name_in_env,
	is_synth_target,
	own_attr,
	own_list,
)
from .validate import NotSynthesized, validate


class SpecifiesPair:
	'''
	Represents a set of an object, its respective name found in specifications, and its specifications
	'''
	def __init__(self):
		self.__pbt_specs__ : list[object] = []  # list of functions for pbt
		self.__unittest_specs__ : list[object] = [] # list of unittest TestCase classes for testing
		self.__objectName__ : str = ""
		self.__object__ : object = None # any object, either function or class type
		self.__globals_env__ : dict = None

	def addObject(self, newObject: object, env: dict):
		'''
		Adds the object to synthesize to this pair, attaching any specifications already registered for it
		'''
		if self.__object__ is not None:
			raise ValueError(f"autosynth: two @synth objects are named {newObject.__name__!r}; names must be unique within a synth_start() run")
		self.__object__ = newObject
		self.__objectName__ = newObject.__name__
		self.__globals_env__ = env
		for spec in self.__pbt_specs__:
			self.__attachSpec__(spec)
		for spec in self.__unittest_specs__:
			self.__attachSpec__(spec)

	def addSpecification(self, spec: object, name: str):
		'''
		Adds a specification (property test function or unittest.TestCase class) for the object with the given name
		'''
		if self.__objectName__ == "":
			self.__objectName__ = name
		if inspect.isclass(spec):
			self.__unittest_specs__.append(spec)
		else:
			self.__pbt_specs__.append(spec)
		self.__attachSpec__(spec)

	def __attachSpec__(self, spec: object):
		if not self.hasObject():
			return
		kind = "__unittest_specs__" if inspect.isclass(spec) else "__pbt_specs__"
		specs = own_list(self.__object__, kind)
		if spec not in specs:
			specs.append(spec)

	def hasSameName(self, name: str):
		'''
		If given name is same as this pair's name
		'''
		return name == self.__objectName__

	def hasObject(self):
		'''
		If object is not none
		'''
		return self.__object__ is not None

	def getObject(self):
		'''
		Returns the object of this pair.
		'''
		return self.__object__

	def getEnv(self):
		'''
		Returns the globals of the module the object was defined in.
		'''
		return self.__globals_env__

	def getObjectName(self):
		'''
		Return the name of the object of this pair
		'''
		return self.__objectName__



# Keeps track of all objects and their specifications (property test functions)
SYNTH_LIST: list[SpecifiesPair] = []

# Objects that have been synthesized: id(original stub) -> (original stub, synthesized object)
SYNTHESIZED: dict[int, tuple[object, object]] = {}

#keeps track of groups and their member objects
GROUPS: dict[str, list[object]] = {}


def _register(obj: object, num_tries, cache, caller_env: dict):
	'''
	Marks obj for synthesis; it is synthesized once synth_start is called.
	'''
	obj.__num_tries__ = num_tries
	obj.__to_synthesize__ = True
	obj.__use_cache__ = cache  # None means "use CACHE_FLAG from the config"
	own_list(obj, "__synth_dependents__")

	for pair in SYNTH_LIST:
		if not pair.hasObject() and pair.hasSameName(obj.__name__):
			pair.addObject(obj, caller_env)
			return obj
	for pair in SYNTH_LIST:
		if pair.hasObject() and pair.hasSameName(obj.__name__):
			pair.addObject(obj, caller_env)  # raises: duplicate name

	pair = SpecifiesPair()
	pair.addObject(obj, caller_env)
	SYNTH_LIST.append(pair)
	return obj


def synth(num_tries : int = None, cache : bool = None):
	'''
	Decorator that marks a function or class to be synthesized when synth_start() is called.

	Usable as @synth, @synth() or @synth(num_tries=..., cache=...).
	num_tries defaults to BASE_NUM_ATTEMPTS from the config; cache defaults to CACHE_FLAG from the config.
	'''
	if callable(num_tries) and not isinstance(num_tries, int):
		# Used as a bare @synth: num_tries is actually the decorated object
		return _register(num_tries, None, None, sys._getframe(1).f_globals)

	def synth_dec(obj: object):
		return _register(obj, num_tries, cache, sys._getframe(1).f_globals)
	return synth_dec


def specifies(f_name: str):
	'''
	Decorator that marks a property test function or unittest.TestCase class as a specification for the
	@synth object with the given name
	'''
	def dec(test_object: object):
		for pair in SYNTH_LIST:
			if pair.hasSameName(f_name):
				pair.addSpecification(test_object, f_name)
				return test_object
		pair = SpecifiesPair()
		pair.addSpecification(test_object, f_name)
		SYNTH_LIST.append(pair)
		return test_object
	return dec


def group(name: str):
	'''Decorator that indicates that the object belongs to a group of given name'''
	def dec(obj: object):
		GROUPS.setdefault(name, []).append(obj)
		return obj
	return dec


def synthdepend(*dependents):
	'''
	Decorator that declares what the synthesized object may use. Each dependent can be:
	  - a group name (str): every object in that group (as registered so far)
	  - a module (e.g. math, or matplotlib.pyplot imported as plt)
	  - a function or class from another module (e.g. datetime): shown to the model as an import
	  - a function or class defined in this module, or any @synth object: shown to the model as source
	'''
	caller_env = sys._getframe(1).f_globals
	caller_module = caller_env.get("__name__")

	def synth_def(obj):
		deps = own_list(obj, "__synth_dependents__")

		for dependent in dependents:
			# group name
			if isinstance(dependent, str):
				if dependent not in GROUPS:
					raise ValueError(f"autosynth: @synthdepend({dependent!r}) on {obj.__name__}: no group named {dependent!r} exists (yet)")
				deps.extend(member for member in GROUPS[dependent] if member is not obj)

			# module
			elif isinstance(dependent, types.ModuleType):
				alias = find_name_in_env(dependent, caller_env)
				if alias is None:
					root = dependent.__name__.split(".")[0]
					if caller_env.get(root) is not sys.modules.get(root):
						raise ValueError(f"autosynth: @synthdepend on {obj.__name__}: module {dependent.__name__} is not imported in {caller_module}")
					alias = dependent.__name__
				deps.append(ModuleDep(dependent, alias))

			# function or class defined here, or another @synth object: show its source
			elif is_synth_target(dependent) or getattr(dependent, "__module__", None) == caller_module:
				deps.append(dependent)

			# function or class imported from elsewhere: show an import line
			elif getattr(dependent, "__module__", None) and getattr(dependent, "__name__", None):
				alias = find_name_in_env(dependent, caller_env) or dependent.__name__
				deps.append(ImportDep(dependent.__module__, dependent, alias))

			else:
				deps.append(dependent)

		return obj

	return synth_def


def updateSynthDeps(obj: object):
	'''
	Replaces dependencies that were synthesized with their synthesized versions.
	Raises NotSynthesized if a dependency that needs synthesizing has not been synthesized.
	'''
	new_deps = []
	for dep in own_attr(obj, "__synth_dependents__", []):
		if not is_synth_target(dep):
			new_deps.append(dep)
		elif id(dep) in SYNTHESIZED:
			new_deps.append(SYNTHESIZED[id(dep)][1])
		elif any(stub is dep or synthed is dep for stub, synthed in SYNTHESIZED.values()):
			new_deps.append(dep)
		else:
			raise NotSynthesized(obj.__name__, f"its dependency {dep.__name__} has not been synthesized; @synth objects must come after the @synth objects they depend on")
	obj.__synth_dependents__ = new_deps


def synth_start(config_file_name: str = None):
	'''
	Synthesizes every object marked with @synth since the last synth_start() call, in the order they were defined.
	Each object is validated against its doctests, unittests and property tests and then bound in place of the stub
	in its module.

	Reads settings from config_file_name (default: autosynth.json in the current directory, if it exists).
	Raises NotSynthesized if an object could not be synthesized.
	'''
	if isinstance(config_file_name, dict):
		# old API: synth_start(globals()); globals are now detected automatically
		config_file_name = None
	config.ensure_loaded(config_file_name)

	global SYNTH_LIST
	pairs, SYNTH_LIST = SYNTH_LIST, []
	env = sys._getframe(1).f_globals

	unmatched = [pair.getObjectName() for pair in pairs if not pair.hasObject()]
	if unmatched:
		raise ValueError(f"autosynth: @specifies names that don't match any @synth object: {', '.join(unmatched)}")

	for pair in pairs:
		obj = pair.getObject()
		env = pair.getEnv()

		try:
			updateSynthDeps(obj)
		except NotSynthesized as e:
			format.test_failure(f"{e}")
			raise

		result = validate(obj, env)
		if result is False:
			format.test_failure(f"Abandoning remaining synth processes (if any), failed to synthesize {obj.__name__}")
			raise NotSynthesized(obj.__name__, "no attempt passed all of its tests")

		SYNTHESIZED[id(obj)] = (obj, result)

	return env

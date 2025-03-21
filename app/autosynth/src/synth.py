from enum import Enum
import inspect
import os
import types
from .validate import validate
from . import globals as globs
from typing import Any
from . import globals
from . import format_utils as format


class ExpenseCategory(Enum):
    BUSINESS = 1
    PERSONAL = 2
    MISC = 3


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
		Attempts to add an object to this pair, printing an  error if they are not compatible through name
		'''
		if(self.__object__ != None or (self.__objectName__ != "" and newObject.__name__ != self.__objectName__)):
			format.test_failure("FATAL ERROR: OBJECT FOR SPECIFICATIONS ATTEMPTING TO BE OVERRIDEN")
		self.__object__ = newObject
		self.__objectName__ = self.__object__.__name__
		for pbt_spec in self.__pbt_specs__:
			self.__addPBTSpec__(pbt_spec)

		for unittest_spec in self.__unittest_specs__:
			self.__addUnitTestSpec__(unittest_spec)
		
		self.__globals_env__ = env


	def addSpecification(self, spec: object, name: str):
		'''
		Attempts to add a specifies to this pair, printing an error if they are not compatible through name
		'''
		if(self.__objectName__ == ""):
			self.__objectName__ = name
		if(name != self.__objectName__):
			format.test_failure("FATAL ERROR: OBJECT FOR SPECIFICATIONS ATTEMPTING TO BE OVERRIDEN")
		
		if inspect.isclass(spec):
			self.__unittest_specs__.append(spec)
			self.__addUnitTestSpec__(spec)
		
		else:
			self.__pbt_specs__.append(spec)
			self.__addPBTSpec__(spec)

	def hasSameName(self,name: str):
		'''
		If given name is same as this pair's name
		'''
		return name == self.__objectName__
	
	def hasObject(self):
		'''
		If object is not none
		'''
		return self.__object__ != None
	
	def __addPBTSpec__(self, spec: object):
		if(self.hasObject()):
			if (hasattr(self.__object__, "__pbt_specs__")):
				self.__object__.__pbt_specs__.append(spec)
			else:
				self.__object__.__pbt_specs__ = [spec]

	def __addUnitTestSpec__(self, spec: object):
		if(self.hasObject()):
			if (hasattr(self.__object__, "__unittest_specs__")):
				self.__object__.__unittest_specs__.append(spec)
			else:
				self.__object__.__unittest_specs__ = [spec]

	def getObject(self):
		'''
		Returns the object of this pair.
		'''
		if(not self.hasObject()):
			format.test_failure("FATAL ERROR: SPECIFICATIONS NOT MATCHED WITH OBJECT")
		else:
			return self.__object__
	
	def getEnv(self):
		'''
		Returns the object of this pair.
		'''
		if(not self.hasObject()):
			format.test_failure("FATAL ERROR: SPECIFICATIONS NOT MATCHED WITH OBJECT/ENV")
		else:
			return self.__globals_env__
		
	def getObjectName(self):
		'''
		Return the name of the object of this pair
		'''
		return self.__objectName__



# Keeps track of all objects and their specifications (property test functions)
SYNTH_LIST: list[SpecifiesPair] = [] 
SYNTHESIZED_ENV: dict = {} # all objects that have been synthesized

#keeps track of groups and their member objects
GROUPS: dict[str, list[object]] = {}

def synth(num_tries : int = None, cache : bool = globs.CACHE_FLAG):
	'''
	Function that wraps the decorator, which allows user to specify the base retry count.

    Defaults to globals.BASE_NUM_ATTEMPTS if not provided.
	'''
	
	def synth_dec(obj: object):
		'''
		Decorator that adds the object to list, to be synthesized once synth_start is called
		'''

		caller_env = inspect.stack()[1].frame.f_globals # hacky way to get the globals environment of caller

		
		obj.__num_tries__ = globs.BASE_NUM_ATTEMPTS if num_tries == None else num_tries
		obj.__to_synthesize__ = True 
		obj.__use_cache__ = cache

		if not hasattr(obj, "__synth_dependents__"):
			obj.__synth_dependents__ = []
		
		global SYNTH_LIST
		foundObject = False
		for pair in SYNTH_LIST:
			if(not pair.hasObject() and pair.hasSameName(obj.__name__)):
				pair.addObject(obj, caller_env)
				foundObject = True
		if(not foundObject):
			objectPair = SpecifiesPair()
			objectPair.addObject(obj, caller_env)
			SYNTH_LIST.append(objectPair)
		return obj
	return synth_dec

 
def specifies(f_name: str):
	'''
	decorator that indicates that the test object is used as a pbt spec for a object with given name
	'''
	def dec(test_object: object):
		global SYNTH_LIST
		hasPair = False
		for pair in SYNTH_LIST:
			if(pair.hasSameName(f_name)):
				hasPair = True
				pair.addSpecification(test_object, f_name)
		if (not hasPair):
			newPair = SpecifiesPair()
			newPair.addSpecification(test_object, f_name)
			SYNTH_LIST.append(newPair)
		return test_object
	return dec 


def group(name: str):
	'''Decorator that indicates that the object belongs to a group of given name'''
	def dec(obj: object):
		if (name in GROUPS):
			GROUPS[name].append(obj)
		else:
			GROUPS[name] = [obj]
		return obj
	return dec

def getObject(name): 
	'''
	Helper that returns the object that has given name from keys in dictionary
	'''
	for pair in SYNTH_LIST:
		if (pair.hasObject() and pair.getObject() == name):
			return pair.getObject()
	return False


def find_name_in_env(dep, env):
	for (name, obj) in env.items():

		if isinstance(obj, type(dep)) and (obj.__name__ == dep.__name__):
			return name

# accepts an arbitrary number of objects
def synthdepend(*dependents):
	def synth_def(object):
		'''
		Decorator to add dependencies
		'''
		if not hasattr(object, "__synth_dependents__"):
			object.__synth_dependents__ = []
		
		for dependent in dependents:
			#Group dependent str
			if isinstance(dependent, str):
				if not dependent in GROUPS:
					raise Exception(f"Given a string dependent, but dependent isn't a known group: {dependent}")
								
				for obj in GROUPS[dependent]:
					object.__synth_dependents__.append(obj)
			
			#Module dependent
			elif isinstance(dependent, types.ModuleType):
				caller_env = inspect.stack()[1].frame.f_globals # hacky way to get the globals environment of caller
				object.__synth_dependents__.append([dependent, find_name_in_env(dependent, caller_env)])

			#imported function/class
			elif hasattr(dependent, "__module__") and (dependent.__module__ != "__main__"):
				object.__synth_dependents__.append([dependent.__module__, dependent])


			#Other (functions or classes)
			else:
				print(object.__name__)
				print(object.__module__) if hasattr(object, "__module__") else print("no module")
				object.__synth_dependents__.append(dependent)
		
		return object
	
	return synth_def


def addDepsToEnvironment(object: object, environment: dict[str, Any]):
	'''
	Adds the dependencies in the object to environment.
	'''

	'''
	for (frm, imp, az, module) in globals.IMPORTS:
		if az != "":
			environment[az] = module
		else:
			environment[imp] = module
	'''

	for dependent in object.__synth_dependents__:
		if not (hasattr(dependent, "__name__")):
			environment[dependent[1]] = dependent[0]
		else:
			environment[dependent.__name__] = dependent
	return True

def updateSynthDeps(object: object):
	global SYNTHESIZED_ENV
	cur_deps = object.__synth_dependents__
	new_deps = []
	for dep in cur_deps:
		if not hasattr(dep, "__to_synthesize__"):
			new_deps.append(dep)

		elif hasattr(dep, "__to_synthesize__") and (dep.__name__ in SYNTHESIZED_ENV):
			new_deps.append(SYNTHESIZED_ENV[dep.__name__])

		else:
			format.test_failure(f"{object.__name__}: Abandoning: unsynthesized dependency: {dep.__name__} is not synthesized yet.")
			return False

	object.__synth_dependents__ = new_deps
	return True

def setConfig(config_file_name = "autosynth.json"):
	'''
	Sets the configuration file, if no config already set
	'''
	if not globals.HAS_CONFIG:
		current_directory = os.getcwd()
		config_file_path = os.path.join(current_directory, config_file_name)
		globals.load_config(config_file_path)
	
	else:
		format.warn_msg("Ignoring attempt to setConfig, config has already been set.")
		

def synth_start(config_file_name="autosynth.json"):
	'''
	Begins synthesizing object after collecting all objects with their list of specifications in the global SYNTH_LIST.
	Each object is then validated in the provided environment, updating the environment as we process objects. 
	'''


	if not globals.HAS_CONFIG:
		setConfig()


	global SYNTH_LIST
	global SYNTHESIZED_ENV
	
	for specPair in SYNTH_LIST:
		env = specPair.__globals_env__

		obj = specPair.getObject()
		failed_synth = (updateSynthDeps(obj) == False)

		#addDepsToEnvironment(obj, env)

		if (not failed_synth):
			failed_synth = (validate(obj, env) == False)
			
		if (failed_synth):
			format.test_failure(f"Abandoning remaining synth processes (if any), failed to synthesize {specPair.getObject().__name__}")
			break
		else:
			obj_name = specPair.getObjectName()
			SYNTHESIZED_ENV[obj_name] = env[obj_name]
		
	SYNTH_LIST = []

	return env

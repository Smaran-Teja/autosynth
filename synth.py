import inspect
from synth.lib.validate import validate
from synth.lib import globals as globs
from typing import Any
from . import globals


class SpecifiesPair:
	'''
	Represents a set of an object, its respective name found in specifications, and its specifications
	'''
	def __init__(self):
		self.__pbt_specs__ : list[object] = []  # list of functions for pbt
		self.__unittest_specs__ : list[object] = [] # list of unittest TestCase classes for testing
		self.__objectName__ : str = ""
		self.__object__ : object = None # any object, either function or class type
		
	
	def addObject(self, newObject: object):
		'''
		Attempts to add an object to this pair, printing an  error if they are not compatible through name
		'''
		if(self.__object__ != None or (self.__objectName__ != "" and newObject.__name__ != self.__objectName__)):
			print("FATAL ERROR: OBJECT FOR SPECIFICATIONS ATTEMPTING TO BE OVERRIDEN")
		self.__object__ = newObject
		self.__objectName__ = self.__object__.__name__
		for pbt_spec in self.__pbt_specs__:
			self.__addPBTSpec__(pbt_spec)

		for unittest_spec in self.__unittest_specs__:
			self.__addUnitTestSpec__(unittest_spec)


	def addSpecification(self, spec: object, name: str):
		'''
		Attempts to add a specifies to this pair, printing an error if they are not compatible through name
		'''
		if(self.__objectName__ == ""):
			self.__objectName__ = name
		if(name != self.__objectName__):
			print("FATAL ERROR: OBJECT FOR SPECIFICATIONS ATTEMPTING TO BE OVERRIDEN")
		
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
			print("FATAL ERROR: SPECIFICATIONS NOT MATCHED WITH OBJECT")
		else:
			return self.__object__
	
	def getObjectName(self):
		'''
		Return the name of the object of this pair
		'''
		return self.__objectName__



# Keeps track of all objects and their specifications (property test functions)
SYNTH_LIST: list[SpecifiesPair] = [] 


#keeps track of groups and their member objects
GROUPS: dict[str, list[object]] = {}

def synth(num_tries : int = globs.BASE_NUM_ATTEMPTS, cache : bool = globs.CACHE_FLAG):
	'''
	Function that wraps the decorator, which allows user to specify the base retry count.

    Defaults to globals.BASE_NUM_ATTEMPTS if not provided.
	'''
	
	def synth_dec(obj: object):
		'''
		Decorator that adds the object to list, to be synthesized once synth_start is called
		'''
		obj.__num_tries__ = num_tries
		obj.__to_synthesize__ = True 
		obj.__use_cache__ = cache

		if not hasattr(obj, "__synth_dependents__"):
			obj.__synth_dependents__ = []
		
		global SYNTH_LIST
		foundObject = False
		for pair in SYNTH_LIST:
			if(not pair.hasObject() and pair.hasSameName(obj.__name__)):
				pair.addObject(obj)
				foundObject = True
		if(not foundObject):
			objectPair = SpecifiesPair()
			objectPair.addObject(obj)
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

# accepts an arbitrary number of objects
def synthdepend(*dependents):
	def synth_def(object):
		'''
		Decorator to add dependencies
		'''
		if not hasattr(object, "__synth_dependents__"):
			object.__synth_dependents__ = []
		
		for dependent in dependents:
			if isinstance(dependent, str):
				if not dependent in GROUPS:
					raise Exception(f"Given a string dependent, but dependent isn't a known group: {dependent}")
				
				print(GROUPS[dependent])
				
				for obj in GROUPS[dependent]:
					object.__synth_dependents__.append(obj)


			else:
				object.__synth_dependents__.append(dependent)
		
		return object
	
	return synth_def


def addNonSynthDepsToEnvironment(object: object, environment: dict[str, Any]):
	'''
	Adds the dependencies in the object to environment, except for the dependencies 
	that are synth objects themselves. 
	'''
	for dependent in object.__synth_dependents__:
		#Only add to environment if dependency is not a synth object
		#This is because replacing a synth object (that was a dependent) 
		# will replace with the empty version before synthesis
		if(not hasattr(dependent, "__to_synthesize__")):
			environment[dependent.__name__] = dependent

	return environment



def synth_start(environment: dict[str, Any]):
	'''
	Begins synthesizing object after collecting all objects with their list of specifications in the global SYNTH_LIST.
	Each object is then validated in the provided environment, updating the environment as we process objects. 
	'''
	#print(GROUPS)
	#adding all required modules to environemnt.
	for (frm, imp, az, module) in globals.IMPORTS:
		if az != "":
			environment[az] = module
		else:
			environment[imp] = module


	global SYNTH_LIST
	synth_deps = {}


	for specPair in SYNTH_LIST:
		obj = specPair.getObject()
		synth_deps[obj.__name__] = []
		for dependent in obj.__synth_dependents__:
			if(hasattr(dependent, "__to_synthesize__")):
				synth_deps[obj.__name__].append(dependent.__name__)
	
	
	#print("Dependents (synth) are as follows: ")
	#for key, value in synth_deps.items():
	#	print(f"{key}: {value}")

	
	#print("\n\nAfter topologically sorting synth dependencies, the following is the evaluation order:")
	#print(list(toposort(synth_deps)))



	#for specPair in SYNTH_LIST:
	#	print(specPair.getObject().__name__)
	
	env = environment
	for specPair in SYNTH_LIST:
		obj = specPair.getObject()
		env = addNonSynthDepsToEnvironment(obj, env) #synth deps would have already been processed before, hence added to env
		ret = validate(obj, env)	
		if (not ret):
			print(f"Abandoning remaining synth processes (if any), failed to synthesize {specPair.getObject().__name__}")
			break
		else:
			env = ret

	SYNTH_LIST = []

	return env

"""class Demo:
    a=0
    @classmethod
    def class_method(cls):
        pass
    @classmethod
    def class_method(cls):
        cls.a+=1
        return cls.a
obj=Demo()
print(obj.class_method())
print(obj.a)"""
##class method
"""class Demo:
    def __init__(self,name,sal):
        self.name=name
        self.sal=sal
    @classmethod
    def class_name(cls,a):
        name,sal=a.split("-")
        return cls(name,int(sal))
obj=Demo.class_name("raj-2000")
print(obj.name,obj.sal)"""
##static method
"""class Demo:
    def __init__(self,name,loc):
        self.name=name
        self.loc=loc
    @classmethod
    def class_name(cls,loc,name):
         cls.loc=loc
         cls.name=name
         return cls.loc,cls.name
    @staticmethod
    def class_msg(msg):
        print(msg)
obj=Demo("raj","coimbatore")
obj.class_msg("hello")
print(obj.class_name("loc","somu"))"""

import os
print(os.getcwd())









        

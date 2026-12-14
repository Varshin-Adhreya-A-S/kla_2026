class Input:
    def __init__(self,side,stage_error,coverage_target,care_areas):
        self.side=side
        self.stage_error=stage_error
        self.coverage_target=coverage_target
        self.care_areas=care_areas

class Rectangle:
    def __init__(self,x,y,w,h):
        self.x=x
        self.y=y
        self.h=h
        self.w=w

class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y


class Hexagon:
    def __init__(self,a):
        self.a=a


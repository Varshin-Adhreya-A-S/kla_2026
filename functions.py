from model import *
import math
"""
def milestone0(given):
    result=[]
    for i in given:
        care_areas=[]
        shots=[]
        s=i.side
        for j in i.care_areas:
            care_areas.append(j)
        for k in care_areas:
            rectangle=Rectangle(k[0],k[1],k[2],k[3])
            count_v=0
            count_h=0
            v_flag=rectangle.h
            h_flag=rectangle.w
            vertical_distance=math.sqrt(3)*s
            horizontal_distance=(3/4)*s
            while True:
                #Move upward
                if 0<=v_flag<=rectangle.h:
                    count_v+=1
                    v_flag-=vertical_distance
                else:
                    break

            while True:
                #move sideways
                if 0<=h_flag<=rectangle.w:
                    count_h+=1
                    h_flag-=horizontal_distance
                else:
                    break
            total_hexagons=count_h*count_v
            shots.append(total_hexagons)
        result.append(shots)
    print(result)

"""


def create_layout(care_areas):
    layout=[]
    for k in care_areas:
        rectangle=Rectangle(k[0],k[1],k[2],k[3])
        point=(rectangle.x,rectangle.y)
        layout.append(point)
    min_point=min(layout)
    max_point=max(layout)

    return [min_point,(min_point[0],min_point[1]+max_point[1]),(min_point[0]+max_point[0],min_point[1]),max_point]

def hex_centers(layout,side):
    min_x=layout[0][0]
    min_y=layout[0][1]

    max_x=layout[3][0]
    max_y=layout[3][1]

    centers=[]
    cx=side+min_x
    cy=(math.sqrt(3)/2)*side+min_y

    centers.append((cx,cy))
    flag_v=1
    flag_h=0
    while True:

        if flag_v:

            height=math.sqrt(3)*side
            if cy+height<max_y:
                cy=cy+height
                cx=cx+height
                centers.append((cx,cy))
            else:
                flag_v=0
                if flag_h==-1:
                    break
                else:
                    flag_h=1
        if flag_h and flag_v==0:

            width=1.5*side
            if cx+width<max_x:
                cx=cx+width
                cy=cy+width
                centers.append((cx,cy))
            else:
                flag_h=-1
            flag_v=1
    return centers
            
def rectangle_points(care_areas,centers):
    rectangles=[]
    filters=[]

    for k in care_areas:
        rectangle=Rectangle(k[0],k[1],k[2],k[3])
        rectangles.append(rectangle)

    for x,y in centers:
         for i in rectangles:
            p1=Point(i.x,i.y)
            p4=Point(i.x+i.w,i.y+i.h)

            if x>p1.x and y>p1.y and x<p4.x and y<p4.y:
                filters.append((x,y))
    return filters
    
def centroid(filters):
    cx=0
    cy=0
    c=0
    for x,y in filters:
        c+=1
        cx+=x
        cy+=y
    c=float(c)
    return [cx/c,cy/c]

def milestone0(data):
    s=data.side
    care_areas=data.care_areas
    layout=create_layout(care_areas)
    centers=hex_centers(layout,s)
    filters=rectangle_points(care_areas,centers)
    centroid_val=centroid(filters)
    return centroid_val

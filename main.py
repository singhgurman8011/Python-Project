from tkinter import *

#Copy the function you wrote in a previous function
def read_shapes(filename):
  data_dict = []

  with open(filename, mode='r') as my_file:
    lines = my_file.readlines()
    for line in lines:
      parts = line.strip('\n').split()
      if len(parts)>=5:
        kind =  parts[0]
        
        dimensions  = [int(parts[1]),int(parts[2]),int(parts[3]),int(parts[4])]
        
        fill = parts[5]
        
        variable  = fill== 'True'
        
        data_dict.append({'kind' : kind, "bounds":dimensions, "fill":variable})
    return data_dict

#Copy the function you wrote in a previous function
def draw_on_canvas(can, shape):
  if shape['kind']=='tri':
      x0 = shape['bounds'][0]
      y0 = shape['bounds'][1]
      x1 = shape['bounds'][2]
      y1 = shape['bounds'][3]
      if shape['fill'] == True:
          fill = 'black'
      else:
          fill = 'white'    
      can.create_polygon(x0,y0,x0,y1,x1,y0,fill = fill)

  if shape['kind']=='rect':
      x0 = shape['bounds'][0]
      y0 = shape['bounds'][1]
      x1 = shape['bounds'][2]
      y1 = shape['bounds'][3]
      if shape['fill']==True:
          fill ='black'
      else:
          fill = 'white'
      can.create_rectangle(x0,y0,x1,y1,fill= fill)

#translates a shape horizontally by a given value
def translate(shape, xtrans):
  new_shape = shape.copy()
  bounds = new_shape['bounds']
  new_shape['bounds'] = [bounds[0] + xtrans, bounds[1], bounds[2] + xtrans, bounds[3]]
  
  return new_shape

#reflects a shape vertically across a line at x axis.

def reflect_v(shape, xval):
  new_shape = shape.copy()
  bounds = new_shape['bounds']
  
  if shape['kind']=='tri':
      new_shape['bounds'] = [2*xval - new_shape['bounds'][0], 
      bounds[1], 
      2*xval - new_shape['bounds'][2], 
      bounds[3]]
      
  elif shape['kind']=='rect':
      new_shape['bounds'] = [2*xval  - new_shape['bounds'][0], 
      bounds[1], 
      2*xval - new_shape['bounds'][2], 
      bounds[3]]
  return new_shape

#reflects a shape horizontally at y axis

def reflect_h(shape, yval):
  new_shape = shape.copy()
  bounds = new_shape['bounds']
  if shape['kind'] == 'tri':
    new_shape['bounds'] = [bounds[0],
    2*yval - new_shape['bounds'][1],
    bounds[2],
    2*yval - new_shape['bounds'][3]]  
  elif shape['kind'] == 'rect':
    new_shape['bounds'] = [bounds[0],
    2*yval - new_shape['bounds'][1],
    bounds[2],
    2*yval - new_shape['bounds'][3]]   
  return new_shape


#rotates a shape 180 degrees about the point which are xcentre and ycentre

def rotate(shape, xcentre, ycentre):
  rotated_shape = shape.copy() 
  # the following if statement creates rectangle 
  if shape['kind']=='rect':
      x0,y0,x1,y1 = shape['bounds']
      rotated_x0 = 2*xcentre-x0
      rotated_y0 = 2*ycentre-y0
      rotated_x1 = 2*xcentre-x1
      rotated_y1 = 2*ycentre-y1
      rotated_shape['bounds'] = [rotated_x0,rotated_y0,rotated_x1,rotated_y1]
  
  if shape['kind'] == 'tri':
      x0,y0,x1,y1 = shape['bounds']
      rotated_x0 = 2* xcentre-x0
      rotated_y0 = 2*ycentre-y0
      rotated_x1 = 2*xcentre-x1
      rotated_y1= 2*ycentre - y1
      rotated_shape['bounds'] = [rotated_x0,rotated_y0,rotated_x1,rotated_y1]
  return rotated_shape

#this function applies a glide refection transformation to the shape
#the shape is translated by xtrans and then reflected across y axis.
def glide_reflect(shape,xtrans,yval):
  new_shape = shape.copy()
  bounds = shape['bounds']
  x0 = bounds[0] + xtrans
  x1 = bounds[2]+ xtrans
  y0 = 2* yval - bounds[1]
  y1 = 2 * yval - bounds[3]
  new_shape['bounds'] = [x0,y0,x1,y1]
   
  return new_shape

#Using the functions above (and any other functions you care to create) 
#implement the make_frieze function set out in the coursework specification
#The implementation shown below should result in GUI output, but the output will not be correct
def make_frieze(filename, frieze_group, repeat_length, height,nbr_repeats):


  #this function creates a frieze pattern on the canvas the frieze pattern is diistributed into 
  #7 different parts through which the canvas will change the shape of it by its own as it is determined
  #in the frieze groups

  root = Tk()
  can = Canvas(root,width = nbr_repeats*repeat_length, height = height, bg='white')
  can.pack()
  dict_shape = read_shapes(filename)
  for shape in dict_shape:
    if frieze_group == 1:   #translation
      dict_shape1 = dict_shape.copy()
      for n in range(nbr_repeats):
        new_shape = translate(shape, n*repeat_length)
        dict_shape1.append(new_shape)
      for shape in dict_shape1:
        draw_on_canvas(can,shape)
    if frieze_group == 2:   #glide reflection
      dict_shape2 = dict_shape.copy()
      
      for n in range(nbr_repeats):    
        orignal_shape = translate(shape,n*repeat_length)
        new_group = glide_reflect(shape,(n+0.5)*repeat_length,height/2)
        dict_shape2.append(new_group)
        dict_shape2.append(orignal_shape)
      for shape in dict_shape2:
        draw_on_canvas(can,shape)

    if frieze_group == 3:   #vertical reflection
              
      for n in range(nbr_repeats):
        shape3 = translate(shape,n*repeat_length)
        new_shape3 = reflect_v(shape,(n+1)*repeat_length/2)

        draw_on_canvas(can, shape3)
        draw_on_canvas(can, new_shape3)



    if frieze_group == 4:   #rotation
      for n in range(nbr_repeats):
        shape4 = translate(shape,n*repeat_length)
        new_shape4 = rotate(shape4,(n+0.5)*repeat_length,height/2)
        draw_on_canvas(can,shape4)
        draw_on_canvas(can, new_shape4)


    if frieze_group == 5:   #horizontal and vertical reflection with rotation
      for n in range(nbr_repeats):
        dict_shape5 = dict_shape.copy()
        shape5 = translate(shape,n*repeat_length)
        new_shape5 = reflect_v(shape,(n+0.5)*repeat_length/2)
        reversed_shape = rotate(shape5,(n+0.5)*repeat_length,height/2)
        reversed_shape2 = rotate(new_shape5,(n+0.5)*repeat_length,height/2)
        draw_on_canvas(can,shape5)
        draw_on_canvas(can,new_shape5)
        draw_on_canvas(can,reversed_shape)
        draw_on_canvas(can,reversed_shape2)

    if frieze_group == 6:   #glide reflection with translation

      dict_shape6 = dict_shape.copy()
      for n in range(nbr_repeats):
        orignal_shape = translate(shape,n*repeat_length)
        new_group = glide_reflect(shape,n*repeat_length,height/2)
        dict_shape6.append(new_group)
        dict_shape6.append(orignal_shape)
      
    
      for shape in dict_shape6:
        draw_on_canvas(can,shape)

    if frieze_group == 7:   #horizontal and vertical reflection
      dict_shape7 = dict_shape.copy()
      for n in range(nbr_repeats):
        shape7 = translate(shape,n*repeat_length)
        new_group = reflect_v(shape7,(n+0.5)*repeat_length)
        reversed_shape = reflect_h(shape7,height/2)
        reversed_shape2 = reflect_h(new_group,height/2)
        draw_on_canvas(can,shape7)
        draw_on_canvas(can,new_group)
        draw_on_canvas(can,reversed_shape) 
        draw_on_canvas(can,reversed_shape2) 

  root.resizable(width = False, height = False)
  root.mainloop()
  

#You can use the code below to test that the output produced by
#make_frieze is correct. Modify the parameters to test the different
#frieze groups
if __name__ == "__main__":
  # make_frieze('foot_vert.txt',1,300,200,3)
  # make_frieze('foot_horiz.txt',2,300,200,3)
  # make_frieze('foot_horiz.txt',3,300,200,3)
  # make_frieze('foot_horiz.txt',4,300,200,3)
  # make_frieze('foot_vert.txt',5,300,200,3)
  # make_frieze('foot_horiz.txt',6,300,200,3)
  make_frieze('foot_horiz.txt',7,300,200,3)

import copy
import opsc
import oobb
import oobb_base
import yaml
import os
import scad_help

def main(**kwargs):
    make_scad(**kwargs)

def make_scad(**kwargs):
    parts = []

    typ = kwargs.get("typ", "")

    if typ == "":
        #setup    
        #typ = "all"
        typ = "fast"
        #typ = "manual"

    oomp_mode = "project"
    #oomp_mode = "oobb"

    test = False
    #test = True

    if typ == "all":
        filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
        #default
        #filter = ""; save_type = "all"; navigation = True; overwrite = True; modes = ["3dpr"]; oomp_run = True; test = False
    elif typ == "fast":
        filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
        #default
        #filter = ""; save_type = "none"; navigation = False; overwrite = True; modes = ["3dpr"]; oomp_run = False
    elif typ == "manual":
    #filter
        filter = ""
        #filter = "test"

    #save_type
        save_type = "none"
        #save_type = "all"
        
    #navigation        
        #navigation = False
        navigation = True    

    #overwrite
        overwrite = True
                
    #modes
        #modes = ["3dpr", "laser", "true"]
        modes = ["3dpr"]
        #modes = ["laser"]    

    #oomp_run
        oomp_run = True
        #oomp_run = False    

    #adding to kwargs
    kwargs["filter"] = filter
    kwargs["save_type"] = save_type
    kwargs["navigation"] = navigation
    kwargs["overwrite"] = overwrite
    kwargs["modes"] = modes
    kwargs["oomp_mode"] = oomp_mode
    kwargs["oomp_run"] = oomp_run
    
       
    # project_variables
    if True:
        pass
    
    # declare parts
    if True:

        directory_name = os.path.dirname(__file__) 
        directory_name = directory_name.replace("/", "\\")
        project_name = directory_name.split("\\")[-1]
        #max 60 characters
        length_max = 40
        if len(project_name) > length_max:
            project_name = project_name[:length_max]
            #if ends with a _ remove it 
            if project_name[-1] == "_":
                project_name = project_name[:-1]
                
        #defaults
        kwargs["size"] = "oobb"
        kwargs["width"] = 1
        kwargs["height"] = 1
        kwargs["thickness"] = 3
        #oomp_bits
        if oomp_mode == "project":
            kwargs["oomp_classification"] = "project"
            kwargs["oomp_type"] = "github"
            kwargs["oomp_size"] = "oomlout"
            kwargs["oomp_color"] = project_name
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""
        elif oomp_mode == "oobb":
            kwargs["oomp_classification"] = "oobb"
            kwargs["oomp_type"] = "part"
            kwargs["oomp_size"] = ""
            kwargs["oomp_color"] = ""
            kwargs["oomp_description_main"] = ""
            kwargs["oomp_description_extra"] = ""
            kwargs["oomp_manufacturer"] = ""
            kwargs["oomp_part_number"] = ""

        part_default = {} 
       
        part_default["project_name"] = project_name
        part_default["full_shift"] = [0, 0, 0]
        part_default["full_rotations"] = [0, 0, 0]
        
        part = copy.deepcopy(part_default)
        p3 = copy.deepcopy(kwargs)
        p3["width"] = 2
        p3["height"] = 3
        p3["thickness"] = 6
        #p3["extra"] = ""
        part["kwargs"] = p3
        nam = "hinge"
        part["name"] = nam
        if oomp_mode == "oobb":
            p3["oomp_size"] = nam
        if not test:
            pass
            parts.append(part)


    kwargs["parts"] = parts

    scad_help.make_parts(**kwargs)

    #generate navigation
    if navigation:
        sort = []
        #sort.append("extra")
        sort.append("name")
        sort.append("width")
        sort.append("height")
        sort.append("thickness")
        
        scad_help.generate_navigation(sort = sort)


def get_base(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("thickness", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    
    #add plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_plate"    
        p3["depth"] = depth
        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)
        
        #add holes seperate
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "p"
        p3["shape"] = f"oobb_holes"
        p3["both_holes"] = True  
        p3["depth"] = depth
        p3["holes"] = "perimeter"
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)

    if prepare_print:
        #put into a rotation object
        components_second = copy.deepcopy(thing["components"])
        return_value_2 = {}
        return_value_2["type"]  = "rotation"
        return_value_2["typetype"]  = "p"
        pos1 = copy.deepcopy(pos)
        pos1[0] += 50
        return_value_2["pos"] = pos1
        return_value_2["rot"] = [180,0,0]
        return_value_2["objects"] = components_second
        
        thing["components"].append(return_value_2)

    
        #add slice # top
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_slice"
        pos1 = copy.deepcopy(pos)
        pos1[0] += -500/2
        pos1[1] += 0
        pos1[2] += -500/2        
        p3["pos"] = pos1
        #p3["m"] = "#"
        oobb_base.append_full(thing,**p3)

def get_hinge(thing, **kwargs):

    prepare_print = kwargs.get("prepare_print", False)
    width = kwargs.get("width", 1)
    height = kwargs.get("height", 1)
    depth = kwargs.get("thickness", 3)                    
    rot = kwargs.get("rot", [0, 0, 0])
    pos = kwargs.get("pos", [0, 0, 0])
    extra = kwargs.get("extra", "")
    
    #add plate
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_rounded_rectangle_rounded"    
        wid_extra = 2.5
        wid = ((width-1) * 15) - 1 + wid_extra
        hei = ((height) * 15) - 1
        dep = (depth)
        size = [wid, hei, dep]
        p3["size"] = size
        p3["radius"] = 5
        #p3["holes"] = True         uncomment to include default holes
        #p3["m"] = "#"
        pos1 = copy.deepcopy(pos)         
        pos1[0] += -0.5 * 15 + wid_extra/2
        p3["radius_rounded"] = 1
        p3["pos"] = pos1
        oobb_base.append_full(thing,**p3)
        
        #add holes seperate
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "p"
        p3["width"] += -1
        p3["shape"] = f"oobb_holes"
        p3["both_holes"] = True  
        p3["depth"] = depth
        p3["holes"] = "perimeter"
        pos1 = copy.deepcopy(pos)
        pos1[0] += -0.5 * 15     
        p3["radius_name"] = "m3"
        p3["pos"] = pos1
        #p3["m"] = "#"
        oobb_base.append_full(thing,**p3)

    #add hole and screws
    clearance = 0.25
    shift_x = (width-1) * 15 - 15/2
    shift_y = ((height * 15)-1) / 2 - clearance/2
    shift_z = depth + 1
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_screw_countersunk"
        p3["nut"] = True
        dep = 6
        p3["depth"] = dep
        p3["radius_name"] = "m3"        
        pos1 = copy.deepcopy(pos)             
        pos1[0] += shift_x
        pos1[1] += -shift_y
        pos1[2] += shift_z        
        p3["pos"] = pos1
        rot1 = copy.deepcopy(rot)
        rot1[0] += 90
        p3["rot"] = rot1
        p3["m"] = "#"
        oobb_base.append_full(thing,**p3)
        p4 = copy.deepcopy(p3)
        p4["nut"] = False
        p4["depth"] = ((height * 15)-1) /2 
        oobb_base.append_full(thing,**p4)
        p31 = copy.deepcopy(p3)
        p31["depth"] = dep + 2
        oobb_base.append_full(thing,**p31)



        p5 = copy.deepcopy(p3)
        pos2 = copy.deepcopy(pos1)
        pos2[1] += ((height * 15)-1)
        p5["pos"] = pos2
        rot2 = copy.deepcopy(rot1)
        rot2[0] += 180
        p5["rot"] = rot2
        oobb_base.append_full(thing,**p5)
        p6 = copy.deepcopy(p5)
        p6["nut"] = False
        p6["depth"] = ((height * 15)-1) /2
        oobb_base.append_full(thing,**p6)
    #rounded rectangle tounded to hold screw
    #clearance = 0.25
    
    dep = 7.5 - clearance
    dep_hinge_tooth = dep
    
    extra_x = 0
    extra_z = 2
    if True:
        #screw_holder
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "positive"
        p3["shape"] = f"oobb_rounded_rectangle_rounded"
        wid = 10 + extra_x
        hei = 10 + extra_z
        dep = dep
        size = [wid, hei, dep]
        p3["size"] = size
        p3["radius_rounded"] = 1
        p3["radius"] = 5
        pos1 = copy.deepcopy(pos)             
        pos1[0] += shift_x  - extra_x/2
        pos1[1] += -shift_y + dep
        pos1[2] += shift_z  - extra_z/2
        p3["pos"] = pos1
        poss = []
        pos11 = copy.deepcopy(pos1)
        #poss.append(pos11)
        for i in range(0,height-1):
            pos12 = copy.deepcopy(pos1)
            pos12[1] += -1/2 + 15 * (i+1)
            poss.append(pos12)
        p3["pos"] = poss
        rot1 = copy.deepcopy(rot)
        rot1[0] += 90
        p3["rot"] = rot1
        #p3["m"] = "#"
        p33 = copy.deepcopy(p3)
        change = clearance/2 - 1/2
        dep2 = dep + change
        p33["size"] = [wid, hei, dep2]
        pos33 = copy.deepcopy(pos1)
        pos33[1] += change - clearance/2
        p33["pos"] = pos33
        p33["m"] = ""
        oobb_base.append_full(thing,**p3)
        oobb_base.append_full(thing,**p33)
        #connect to the hing bottom
        if True:
            p3 = copy.deepcopy(kwargs)
            p3["type"] = "positive"
            p3["shape"] = f"oobb_rounded_rectangle_rounded"
            wid = 20
            hei = depth
            dep = dep_hinge_tooth
            size = [wid, hei, dep]
            p3["size"] = size
            p3["radius_rounded"] = 1
            p3["radius"] = 2
            pos2 = copy.deepcopy(pos1)             
            pos2[0] += -wid/2 +1 + 4
            pos2[1] += 0
            pos2[2] += -depth/2-1 + extra_z/2
            poss = []
            pos11 = copy.deepcopy(pos2)
            #poss.append(pos11)
            for i in range(0,height-1):
                pos12 = copy.deepcopy(pos2)
                pos12[1] += -1/2 + 15 * (i+1)
                poss.append(pos12)
            p3["pos"] = poss
            rot1 = copy.deepcopy(rot)
            rot1[0] += 90
            p3["rot"] = rot1
            p33 = copy.deepcopy(p3)
            change = clearance/2 - 1/2
            dep2 = dep + change
            p33["size"] = [wid, hei, dep2]
            pos33 = copy.deepcopy(pos2)
            pos33[1] += change - clearance/2
            p33["pos"] = pos33
            #p3["m"] = "#" 
            oobb_base.append_full(thing,**p3)
            oobb_base.append_full(thing,**p33)
        #negative for clearance
        if False:
            p3 = copy.deepcopy(kwargs)
            p3["type"] = "negative"
            p3["shape"] = f"oobb_rounded_rectangle_rounded"
            wid = 20
            hei = 20
            dep = height * 15 + 5
            size = [wid, hei, dep]
            p3["size"] = size
            p3["radius_rounded"] = 1
            p3["radius"] = 5
            pos2 = copy.deepcopy(pos1)             
            pos2[0] += -hei/2
            pos2[1] += -8.5 + dep
            pos2[2] += wid/2
            p3["pos"] = pos2
            rot1 = copy.deepcopy(rot)
            rot1[0] += 90
            p3["rot"] = rot1
            #p3["m"] = "#"
            oobb_base.append_full(thing,**p3)

    #add holes for screws
    if True:
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_screw_countersunk"
        p3["depth"] = depth
        p3["radius_name"] = "m3"        
        pos1 = copy.deepcopy(pos)
        pos1[0] += -7.5
        pos1[1] += 0
        pos1[1] += 15
        pos1[2] += depth
        poss = []
        pos11 = copy.deepcopy(pos1)
        poss.append(pos11)
        for i in range(0,height-1):
            pos12 = copy.deepcopy(pos1)
            pos12[1] += -15 * (i+1)
            poss.append(pos12)
        p3["pos"] = poss
        rot1 = copy.deepcopy(rot)
        rot1[0] += 0
        p3["rot"] = rot1
        p3["m"] = "#"
        oobb_base.append_full(thing,**p3)

    if prepare_print:
        #open
        if False:
            #put into a rotation object
            components_second = copy.deepcopy(thing["components"])
            return_value_2 = {}
            return_value_2["type"]  = "rotation"
            return_value_2["typetype"]  = "p"
            pos1 = copy.deepcopy(pos)
            pos1[0] += 15
            return_value_2["pos"] = pos1
            return_value_2["rot"] = [0,0,180]
            return_value_2["objects"] = components_second
            
            thing["components"].append(return_value_2)
        #closed
        if True:
            #put into a rotation object
            components_second = copy.deepcopy(thing["components"])
            return_value_2 = {}
            return_value_2["type"]  = "rotation"
            return_value_2["typetype"]  = "p"
            pos1 = copy.deepcopy(pos)
            pos1[0] += 0
            pos1[2] += 8 + 6
            return_value_2["pos"] = pos1
            return_value_2["rot"] = [0,180,180]
            return_value_2["objects"] = components_second
            
            thing["components"].append(return_value_2)

    
        #add slice # top
        p3 = copy.deepcopy(kwargs)
        p3["type"] = "n"
        p3["shape"] = f"oobb_slice"
        pos1 = copy.deepcopy(pos)
        pos1[0] += -500/2
        pos1[1] += 0
        pos1[2] += -500/2        
        p3["pos"] = pos1
        #p3["m"] = "#"
        #oobb_base.append_full(thing,**p3)

if __name__ == '__main__':
    kwargs = {}
    main(**kwargs)
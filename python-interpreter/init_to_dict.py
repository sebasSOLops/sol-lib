from syntax.initializations import *



class translation():
    def __init__(self,initializations: str | list[str] , out_name = "default"):
        self.initializations = initializations
        self.out_name = out_name

    def translation_core(self, n):
    
        translation = []
    
        if len(n) != 0 and len(n) == 2: 
            
                t_count = 0
                e_count = 0
                m = ""
                space_flag = False
            
                for index,tab in enumerate(n[0]):
                
                
                    if tab == "\t":
                        t_count += 1
                        m += ""
                    elif tab == " " and space_flag == False:
                        e_count += 1
                        m += ""
                    else: 
                        space_flag = True
                        m += n[0][index]

                n[0] = ("\t"*t_count) + (" "*e_count) + "\"" + m + "\""
                translation = (n[0] + ":" + n[1] + ",\n")
        return translation
    
    def init_to_dict(self, n = None) -> str:
        if n != None:
            self.initializations = n

        # a = b = c = x
        variables = None
        source = None
        formated_vars = []


        # a, b = x, y
        var_arr_def = []
        obj_arr_def = []

        # indentation

        translation = []
        
        if type(self.initializations) == str: local_initializations = self.initializations.split('\n')
        head, tail = f"{self.out_name} = " + "{\n" , "}\n"
    
        for i in local_initializations:
            var_e_tab = 0
            var_t_tab = 0
            
            for j in i:
                    if j == " ":
                        var_e_tab += 1
                    elif j == "\t":
                        var_t_tab += 1
                    else: break

            init_operator_count = char_enum(i,"=")
            
            if "=" not in i:       
                continue
            elif init_operator_count == 1:                  
                n = i.split("=")
            elif init_operator_count > 1:
                n = i.split("=")

                variables, source = n[:-1], n[-1]

                for index,i in enumerate(variables):
                    space = []
                    for j in i:
                        if j in [" ", "\t"]:
                            pass
                        else:
                            space.append(j)
                    
                    variables[index] = ''.join(space)
                            

                for i in variables:
                    formated_vars.append(f"{("\t"*var_t_tab) + (" "*var_e_tab) + i}")


            # inicializacion compleja
            
            if "," in n[0]:

                var_arr = n[0].split(",")

                for index,i in enumerate(var_arr[1:]):
                    sorted_i = ""
                    for sorted in i:
                        if sorted != " ":
                            sorted_i += sorted
                        else: pass
                    var_arr[index + 1] = ("\t"*var_t_tab) + (" "*var_e_tab) + sorted_i


                obj_arr = []


                object_flag = 0
                child_flag = 0

                counter = 0

                object_ = []
                
                for i in n[1]:
                    if i in ["[", "{",] and object_flag == 0:   object_flag += 1
                    elif i in ["[", "{",] and object_flag == 1: child_flag += 1

                    if i in ["]", "}",] and child_flag == 0: object_flag -= 1 
                    elif i in ["]", "}",] and object_flag == 1: child_flag -= 1

                    # object_flag -= 1  :if i in ["]", "}",] and child_flag == 0: 
                    # child_flag -= 1   :elif i in ["]", "}",] and object_flag == 1:


                    if i == "," and object_flag == 0:
                        object_ = ''.join(object_)
                        obj_arr.append(object_)
                        object_ = []
                    elif counter + 1 == len(n[1]): 
                        object_.append(i)
                        object_ = ''.join(object_)
                        obj_arr.append(object_)
                        object_ = []
                    else: 
                        object_.append(i)
                    
                    counter += 1

                if len(obj_arr) != len(var_arr): 
                    print("debug: obj_arr and var_arr not equal")
                    print(f"var_arr: {var_arr} obj_arr:{obj_arr}")
                    print("------------------------------------")
                    return
    
                for i,j in zip(var_arr, obj_arr):
                    m, n = "", ""
    
                    for x in i:
                        m += x
                    for y in j:
                        if y not in [" ", "\t"]: n += y 
                        else:                    pass
    
                    var_arr_def.append(m)
                    obj_arr_def.append(n)
    
            if len(n) != 0 or len(n) == 2: 
                if len(var_arr_def) != 0:
                    for index,i in enumerate(var_arr_def):
                        n = [i, obj_arr[index]] 
                        translation.append(self.translation_core(n))
                    var_arr_def, obj_arr = [], []

                elif len(formated_vars) != 0 and source:
                    print(formated_vars, source)
                    for i in formated_vars:
                        n = [i, source]
                        translation.append(self.translation_core(n))
                    formated_vars = source = []                   
                else:
                    translation.append(self.translation_core(n))
    
        for i in translation: print(i)
        body = ''.join(translation)
        body = body[:-2]
        body += "\n"
        
        translation = head + body + tail

        return translation
    
x = """

    x = a = b = c = 1
    january, december = [1,31], [1,31]
    
    december_weekend = [6,7,13,14,20,21,27,28]
    january_weekend = [4,5,11,12,25,26]

    december_dayoff = [8,24,25,31]
    january_dayoff = [1,6]

    december_fridays = [5,12,19]
    january_fridays = [3,10,17,24,31]

    december_intensive_shift = [22,23,26,29,30]

    TOTAL_HOURS = None
    TOTAL_DAYS = None
"""

y = """
            a = 1
            b = 2 
            c = 3 

            n = m = j = k = 0
"""
x = translation(x)
print(x.init_to_dict())
print(x.init_to_dict(y))




# n[0]

#
# n[1]

# n[2]




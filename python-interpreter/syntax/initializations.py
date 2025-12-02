init_cases = {
    "= > 1",
    ", >"
}

def char_enum(initialization: str , char: str ) ->int:
    counter = 0

    for i in initialization:
        if i == char: counter += 1 
    
    return counter


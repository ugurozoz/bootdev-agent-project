import os


def write_file(working_directory, file_path, content):
    absolute_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    absolute_working_path = os.path.abspath(working_directory)
    dir_name = os.path.dirname(file_path)
    
    #print("DIR NAME :", dir_name)
    
    if not(absolute_file_path.startswith(absolute_working_path)):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
        
    dir_part = os.path.dirname(absolute_file_path)
    #print("DIR PART",dir_part)
    if not(os.path.exists(absolute_file_path)):
        try:
            os.makedirs(dir_part, exist_ok=True)
        except:
            return f"Error: {dir_part} could not be created"
        
        
    
    #print("ABSOLUTE PATH",absolute_file_path)
    
    try:
        with open(absolute_file_path, "w") as f:
            #print("writing file")
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except:
        return f"Error: {file_path} could not be opened"
    
    
    
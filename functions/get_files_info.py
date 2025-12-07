import os




def get_files_info(working_directory, directory="."):
    my_path =os.path.abspath(os.path.join(working_directory, directory))
    working_dir = os.path.abspath(working_directory)
    target_dir = os.path.abspath(os.path.join(working_directory, directory))
    
    
    if directory == ".":
        print(f"Result for current directory:")
    else:
        print(f"Result for '{directory}' directory:")
    if not(target_dir.startswith(working_dir)):        
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    if not(os.path.isdir(my_path)):
        
        return f'Error: "{directory}" is not a directory'
       
    abs_path = os.path.abspath(my_path)
    dir_contents = os.listdir(my_path)
    
    #print("ABS PATH",abs_path)
    #print("RELATIVE PATH", my_path)
    try:
        content_list = []
        for content in dir_contents:
        
            file_path = os.path.join(abs_path,content)
            file_size = os.path.getsize(file_path)
            is_dir = os.path.isdir(file_path)
            
            content_list.append(f"- {content}: file_size={file_size} bytes, is_dir={is_dir}")
            
            #- src: file_size=128 bytes, is_dir=True
            #- package.json: file_size=1234 bytes, is_dir=False
        content_list_joined = '\n'.join(content_list)
        return f"{content_list_joined}"
    except Exception as e:
        return f"Error listing files: {e}"
        
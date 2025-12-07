import os
import subprocess

def main():
    run_python_file("calculator", "tests.py")

def run_python_file(working_directory, file_path, args=[]):
    
    
    absolute_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    absolute_working_path = os.path.abspath(working_directory)
    
    
    if not(absolute_file_path.startswith(absolute_working_path)):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    #print(absolute_file_path, file_path)
    
    if not(os.path.exists(absolute_file_path)):
        
        return f'Error: File "{file_path}" not found.'
    
    if file_path[-2:] != 'py':
        
        return f'Error: "{file_path}" is not a Python file.'
    try:
        commands = ["python", absolute_file_path]
        if args:
            commands.extend(args)
        
        result = subprocess.run(
            commands,
            timeout = 30,
            capture_output=True, 
            text=True,
            cwd=absolute_working_path,
            )
        
        output = []
        if result.stdout:
            output.append(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            output.append(f"STDERR:\n{result.stderr}")

        if result.returncode != 0:
            output.append(f"Process exited with code {result.returncode}")

        return "\n".join(output) if output else "No output produced."

    except Exception as e:
        return f"Error: executing Python file: {e}"
        
      

if __name__ == "__main__":
    main()
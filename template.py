import os

def create_project_structure():
    # Define the folder structure (relative to current directory)
    folders = [
        "data",
        "models", 
        "notebooks",
        "src"
    ]
    
    # Define the files to create
    files = [
        "requirements.txt",
        "README.md",
        "app.py",
        os.path.join("src", "data_loader.py"),
        os.path.join("src", "train.py"),
        os.path.join("src", "evaluate.py"),
        os.path.join("src", "predict.py"),
        os.path.join("src", "__init__.py")
    ]
    
    # Create all directories
    for folder in folders:
        os.makedirs(folder, exist_ok=True)
        print(f"Created directory: {folder}")
    
    # Create all files
    for file in files:
        # Create parent directories if they don't exist
        os.makedirs(os.path.dirname(file) if os.path.dirname(file) else '.', exist_ok=True)
        
        with open(file, 'w') as f:
            # Add basic content to Python files
            if file.endswith('.py'):
                f.write('"""\nModule for toxic comment classifier\n"""\n\n# Add your code here\n')
            elif file == 'README.md':
                f.write('# Toxic Comment Classifier\n\nA machine learning project for classifying toxic comments.\n')
            elif file == 'requirements.txt':
                f.write('# Add your dependencies here\n')
        print(f"Created file: {file}")
    
    print(f"\nProject structure created successfully in current directory: {os.getcwd()}")

if __name__ == "__main__":
    create_project_structure()
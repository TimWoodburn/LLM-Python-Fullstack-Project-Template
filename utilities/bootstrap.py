import sys
from pathlib import Path

def main():
    project_root = Path(__file__).parent.parent
    # Get the name of the directory the project is in
    project_name = project_root.name
    
    print(f"==========================================")
    print(f"   Bootstrapping Project: {project_name}")
    print(f"==========================================")
    
    # Files to process for placeholder replacement
    files_to_process = [
        project_root / "README.md",
        project_root / "utilities" / "verify_docs.py"
    ]
    
    # Also search all markdown files in docs/
    docs_dir = project_root / "docs"
    if docs_dir.exists():
        for doc in docs_dir.rglob("*.md"):
            files_to_process.append(doc)
        
    count = 0
    for file_path in files_to_process:
        if not file_path.exists():
            continue
            
        try:
            content = file_path.read_text(encoding="utf-8")
            if "${REPO_NAME}" in content:
                new_content = content.replace("${REPO_NAME}", project_name)
                file_path.write_text(new_content, encoding="utf-8")
                print(f"  ✅ Initialized: {file_path.relative_to(project_root)}")
                count += 1
        except Exception as e:
            print(f"  ❌ Error processing {file_path}: {e}")
            
    if count > 0:
        print(f"------------------------------------------")
        print(f"Successfully initialized {count} files.")
    else:
        print("No placeholders found. Project already initialized.")

if __name__ == "__main__":
    main()

import socket
from pathlib import Path


def check_host_ports(env_file):
    """Checks if ports defined in .env are already in use on the host."""
    if not env_file.exists():
        return

    print("  🔍 Checking host ports for conflicts...")
    port_vars = ["NGINX_PORT", "BACKEND_PORT", "MINIO_PORT"]
    conflicts = []

    try:
        content = env_file.read_text(encoding="utf-8")
        for line in content.splitlines():
            if "=" in line:
                key, val = line.split("=", 1)
                if key.strip() in port_vars:
                    try:
                        port = int(val.strip())
                        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                            s.settimeout(0.1)
                            if s.connect_ex(("127.0.0.1", port)) == 0:
                                conflicts.append((key.strip(), port))
                    except (ValueError, socket.error):
                        continue
    except Exception:
        pass

    if conflicts:
        print("  [NETWORK CONFLICT] The following ports are already in use on your host:")
        for key, port in conflicts:
            print(f"    - {key}: {port}")
        print("  ⚠️  Orchestration may fail. Consider shifting these in your .env file.")
    else:
        print("  ✅ No port conflicts detected.")


def main():
    project_root = Path(__file__).parent.parent
    # Get the name of the directory the project is in
    project_name = project_root.name
    
    print("==========================================")
    print(f"   Bootstrapping Project: {project_name}")
    print("==========================================")
    
    # Environmental checks
    env_file = project_root / ".env"
    env_example = project_root / ".env.example"
    
    if not env_file.exists() and env_example.exists():
        try:
            content = env_example.read_text(encoding="utf-8")
            env_file.write_text(content, encoding="utf-8")
            print("  ✅ Created: .env (from .env.example)")
            print("  [IMPORTANT] Please review .env for any environment-specific overrides.")
            
            # Run port check after potential creation
            check_host_ports(env_file)
        except Exception as e:
            print(f"  ❌ Failed to create .env: {e}")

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
            
    if count > 0 or not env_file.exists():
        print("------------------------------------------")
        if count > 0:
            print(f"Successfully initialized {count} files.")
        if not env_file.exists():
            print("⚠️ WARNING: No .env found and no .env.example to copy from.")
    else:
        print("------------------------------------------")
        print("Project is initialized and .env is present.")
    
    # Final port check
    check_host_ports(env_file)

if __name__ == "__main__":
    main()

def parser(path: str) -> dict:
    """Parse the given file and return its contents as a dictionary.

    Args:
        path (str): The path to the file to be parsed
    """
    try:
        with open(path, 'r') as file:
            pakage_dict = {}
            data  = file.read()
            for i in data.splitlines():
                if i and not i.startswith('#'):
                    pkg_name, pkg_version = i.split('==')
                    pakage_dict[pkg_name.strip()] = pkg_version.strip()
        return pakage_dict
    except FileNotFoundError:
        print(f"file not found in {path}")
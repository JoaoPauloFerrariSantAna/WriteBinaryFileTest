import os

_FILE_DIR = "."
_FILE_NAME = "test.bin"

FileName = str
InputText = str

def does_file_exists(fname: FileName) -> bool:
    """
    :param fname: the file name to check
    :type fname: FileName
    :return: An bool that indicates that the file does exists
    :rtype: bool
    """
    if(os.path.isfile(fname)):
        return True

    return False

def create_file(fname: FileName) -> None:
    """
    :param fname: the file name to use to create
    :type fname: str
    """
    fd = open(fname, "x")

    fd.close()

def write_into_bin_file(fname: FileName, in_text: InputText) -> None:
    if(not does_file_exists(fname)):
        create_file(fname)

    fd = open(fname, "+bw")

    fd.write(bytes(in_text, "utf-8"))

    fd.close()

def main() -> int:
    full_file = f"{_FILE_DIR}/{_FILE_NAME}"

    write_into_bin_file(full_file, "abc")

    return 0

if(__name__ == "__main__"):
    main()
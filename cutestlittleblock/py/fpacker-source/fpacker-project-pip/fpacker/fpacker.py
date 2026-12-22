"""Use to pack and copy files"""
import time,os,inspect

#---defblock---#

def copyer(path: str, name: str, skip: "int | tuple | list") -> None:
    """
    Use to copy a file to a given path with a given name.

    First parameter is the path where the file should been copyed.

    Second parameter is the copy file`s name.

    Third parameter is the range that you want to skip in the file when you copy it, x means skip row x,
    (s, e) means skip form row e to row s, and you can use a list/tuple to pack it.
    """
    ori = os.path.abspath( inspect.stack()[1].frame.f_globals["__file__"] )
    # The original path.
    timedir = time.strftime("%Y_%m_%d_%H")
    # The copy time.
    code = ""
    # File`s code.
    os.makedirs(
                os.path.join(
                             os.path.abspath(path),
                             #The given path.
                             timedir
                             ),
                exist_ok = True
                )
    # Creat the copy dir.
    end = os.path.join( os.path.abspath(path), timedir, name )
    #The end path.
    with open(ori, "r", encoding = "utf-8") as f:
    # Copy.
        for i, line in enumerate(f, start = 1):
            if not isinstance(skip, tuple):
                skip = (skip, skip)
            if skip[0] <= i <= skip[1]:
                continue
            code += line

    with open(end, "w", encoding = "utf-8") as f:
    # Write.
        f.write(code)

#---defblock---#

def packer(path: str, name: str, filepack: list, skips: list) -> None:
    """
    Use to pack a stack of files in same path into a given file.

    First parameter is the path where the file should been copyed.

    Second parameter is the copy file`s name.

    Third parameter is a list of the files you want to copy, they`ll be wroten in the copy file in turn

    Fourth parameter is a list of the range you want to skip, they`re corresponding to the filepack,
    the roles of skip are same to copyer.
    """
    ori = os.path.dirname( os.path.abspath( inspect.stack()[1].frame.f_globals["__file__"] ) )
    # The original path.
    timedir = time.strftime("%Y_%m_%d_%H")
    # The copy time.
    code = ""
    # File`s code.
    os.makedirs(
                os.path.join(
                             os.path.abspath(path),
                             #The given path.
                             timedir
                             ),
                exist_ok = True
                )
    # Creat the copy dir.
    end = os.path.join(os.path.abspath(path), timedir, name)
    # The end path.
    for n, p in enumerate(filepack):
    # Copy.
        with open(os.path.join(ori, p), "r", encoding = "utf-8") as f:
            for i, line in enumerate(f, start = 1):
                if not isinstance(skips[n], tuple):
                    skips[n] = (skips[n], skips[n])

                if skips[n][0] <= i <= skips[n][1]:
                    continue

                code += line

        code += "\n"

    with open(end, "w", encoding = "utf-8") as f:
    # Write.
        f.write(code)
#!/usr/bin/env python3
"""
pp. 41
#!/usr/bin/env python3
shebang line is used to tell the system that this file should be run using the python3 interpreter. The chmod command is used to change the permissions of the file to make it executable.

chmod u+x RunningCommandsFromPython.py make this file executable

Beyond the basic Stuff: Running commands from Python
pp. 27

"""
import locale
import subprocess

procObj = subprocess.run(['ls', '-al'],  check=True, stdout=subprocess.PIPE)
# print(procObj.stdout)

outputStr = procObj.stdout.decode(locale.getdefaultlocale()[1])
print(outputStr)

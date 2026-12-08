import os
import subprocess

subprocess.Popen(args="/bin/ls -l", shell=True)
subprocess.call(args="/bin/ls -l", shell=True)
subprocess.run(args="/bin/ls -l", shell=True)
subprocess.check_call(args="/bin/ls -l", shell=True)
subprocess.check_output(args="/bin/ls -l", shell=True)

subprocess.Popen(args="/bin/ls %s" % ("-l",), shell=True)
subprocess.call(command="/bin/ls -l", shell=True)

os.popen(cmd="/bin/ls -l")

subprocess.Popen(args=["/bin/ls", "-l"], shell=False)

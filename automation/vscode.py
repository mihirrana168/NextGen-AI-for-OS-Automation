import subprocess
import os

def open_project(path):
    subprocess.Popen(f'code "{path}"', shell=True)

def run_terminal_command(command):
    subprocess.Popen(command, shell=True)
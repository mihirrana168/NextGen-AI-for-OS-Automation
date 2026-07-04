memory = []

def remember(command):

    with open("jarvis_memory.txt","a") as f:
        f.write(command + "\n")

def get_memory():

    return memory



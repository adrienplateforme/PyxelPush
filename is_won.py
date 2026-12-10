import variable

def is_won():
    for target in variable.targets:
        if target not in variable.boxes:
            return False
    return True

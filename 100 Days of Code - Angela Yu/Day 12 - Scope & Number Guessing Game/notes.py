# Local Scope: Only accessible to some function with which the variable or function exists
# Global Scope: Variable or function accessible to all functions within the file
#   Global scope variables should not be modified as this can lead to less stability
#   Instead we should return variables to modify
#   Good for constant variables that we do not change
#   Global variables should be written in all uppercase i.e. ALL_STATES


global_scope_var = 1


def global_scope_fn():
    def local_scope_fn(): # This is a local scope function. Cannot be called outside global_scope_fn()
        local_scope_var = 2  # This is a local scope variable. Cannot be called outside this function
        print(f"This is a local scope function. \nlocal_scope_var: {local_scope_var}")

    local_scope_fn()
    global global_scope_var # Explicitly declare our global variable to allow use in our local scope
    global_scope_var = 2
    print(f"global_scope_var inside function: {global_scope_var}")


global_scope_fn()

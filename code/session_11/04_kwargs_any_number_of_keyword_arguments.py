# Step 4: **kwargs: any number of keyword arguments
# Session 11: Advanced Functions


# ==== **kwargs: any number of keyword arguments ====
# A parameter with a double star collects all the extra keyword arguments into a
# dictionary. By habit it is called kwargs.

# ---- Example ----
def profile(**kwargs):
    print(kwargs, type(kwargs))
    for key, value in kwargs.items():
        print(key, "=", value)

profile(name="Aman", age=20, city="Delhi")

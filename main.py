import pandas as pd

if __name__ == '__main__':
    #pour voir la version
    print(pd.__version__)
    mydataset = {
        'cars': ["BMW", "Volvo", "Ford"],
        'passings': [3, 7, 2]
    }
    myvar = pd.DataFrame(mydataset)
    print(myvar)

    print("---------------------------------------")

    #create series
    a = [2, 7, 4]
    var = pd.Series(a)
    print(var)

    print("---------------------------------------")

    #create labels
    b = [2, 5, 9]
    vars = pd.Series(b, index = ["a", "z", "d"])
    print(vars)



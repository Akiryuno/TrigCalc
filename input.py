import math as mt
deg = None
rad = None

def getangle():
    while True:
        try:
            dr = input("Is the angle in degrees. Y/N ")
            dr = dr.lower()
            if dr not in ("y", "n"):
                print("Stfu")
                continue
        
            v = float(input("Enter the angle "))

            if dr == "y":
               v = v%360
               return mt.radians(v)
            else:
               return v
        except ValueError:
            print("Stfu")

      

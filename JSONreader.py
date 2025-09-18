while True:
    try:    
        import pandas as pd
        import time as tm
        import sys

        print("You must choose an orient mode to use JSONreader")
        print("Please choose an orient mode to continue without errors:\n1. I - Index (Default)\n2. R - Records\n3. C - Columns")
        print("4. S - Split\n5. < - Quit\nEnter orient mode:",end="")
        o_mode = str(input(" "))
        
        
        if o_mode.lower() in ["1","i"]:
            print("i - Info\n< - Back")
            while True:
                mode: str = (input("Type your JSON (without .json) or enter one of the modes above: "))

                if mode=="<":
                    print("Exiting JSONreader [I]...")
                    break
                elif mode.lower()=="i":
                    if __name__ == "__main__":

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: No\nFile path: {__file__}")
                    else:

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: Yes\nFile path: {__file__}")
                else:
                    json_struct = ".json"
                    mode += json_struct
                    b = pd.read_json(mode)
                    print(f"{b}\n")

        elif o_mode.lower() in ["2","r"]:
            print("i - Info\n< - Back")
            while True:
                mode: str = (input("Type your JSON (without .json) or enter one of the modes above: "))

                if mode=="<":
                    print("Exiting JSONreader [R]...")
                    break
                elif mode.lower()=="i":
                    if __name__ == "__main__":

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: No\nFile path: {__file__}")
                    else:

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: Yes\nFile path: {__file__}")
                else:
                    json_struct = ".json"
                    mode += json_struct
                    b = pd.read_json(mode, orient='records')
                    print(f"{b}\n")

        elif o_mode.lower() in ["3","c"]:
            print("i - Info\n< - Back")
            while True:
                mode: str = (input("Type your JSON (without .json) or enter one of the modes above: "))

                if mode=="<":
                    print("Exiting JSONreader [C]...")
                    break
                elif mode.lower()=="i":
                    if __name__ == "__main__":

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: No\nFile path: {__file__}")
                    else:

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: Yes\nFile path: {__file__}")
                else:
                    json_struct = ".json"
                    mode += json_struct
                    b = pd.read_json(mode, orient='columns')
                    print(f"{b}\n")

        elif o_mode.lower() in ["4","s"]:
            print("i - Info\n< - Back")
            while True:
                mode: str = (input("Type your JSON (without .json) or enter one of the modes above: "))

                if mode=="<":
                    print("Exiting JSONreader [S]...")
                    break
                elif mode.lower()=="i":
                    if __name__ == "__main__":

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: No\nFile path: {__file__}")
                    else:

                        print(f"\nJSONreader")
                        print(f"MADE WITH PYTHON 3.11.4 | Current Python version: {sys.version:.6}")
                        print(f"MADE WITH PANDAS 2.3.1 | Current Pandas version: {pd.__version__}")
                        print(f"Being imported: Yes\nFile path: {__file__}")
                else:
                    json_struct = ".json"
                    mode += json_struct
                    b = pd.read_json(mode, orient='split')
                    print(f"{b}\n")

        elif o_mode in ["5","<"]:
            print("Exiting JSONreader...")
            break

    except FileNotFoundError:
        print("Sorry, but your JSON file was not found. Please try again. The reader will come back in 5 seconds.")
        tm.sleep(5)
    except pd.errors.EmptyDataError:
        print("Sorry, but check your JSON again. It might be empty. The reader will come back in 5 seconds.")
        tm.sleep(5)
    except pd.errors.ParserError:
        print("Sorry, but your CSV file doesn't have the structure of a CSV (Rows and Columns). The reader will come back in 5 seconds.")
        tm.sleep(5)
    except ValueError:
        print("Sorry, but please check your orientation mode. The reader will come back in 5 seconds.")
        tm.sleep(5)
    except TypeError:
        print("Sorry, we encountered a TypeError. Please check your JSON again. The reader will come back in 5 seconds.")
        tm.sleep(5)
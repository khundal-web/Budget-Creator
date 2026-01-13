from tkinter import *
from tkinter import ttk

root = Tk()
class GUI:
    def __init__(self,root):
        root.title("Budget checker")
        mainframe = ttk.Frame(root, padding=(5,5,15,15))
        mainframe.grid(column=0, row=0, sticky=(N,W,E,S))

        self.income = IntVar()
        ie = ttk.Entry(mainframe, textvariable=self.income)
        ttk.Label(mainframe, text="Income").grid(column=1,row=1, sticky=N)
        ie.grid(column=2,row=1)

        self.rent = IntVar()
        re = ttk.Entry(mainframe, textvariable=self.rent)
        ttk.Label(mainframe, text="Rent").grid(column=1,row=2, sticky=N)
        re.grid(column=2,row=2, sticky=N)

        self.shopping = IntVar()
        se = ttk.Entry(mainframe, textvariable=self.shopping)
        ttk.Label(mainframe, text="Shopping").grid(column=1,row=3, sticky=N)
        se.grid(column=2,row=3, sticky=N)

        self.subscription = IntVar()
        sbe = ttk.Entry(mainframe, textvariable=self.subscription)
        ttk.Label(mainframe, text="Subscription").grid(column=1,row=4, sticky=N)
        sbe.grid(column=2,row=4, sticky=N)

        self.Total = StringVar()
        te = ttk.Label(mainframe, textvariable=self.Total)
        ttk.Label(mainframe, text="Total Remaining").grid(column=1,row=5, sticky=N)
        te.grid(column=2,row=5, sticky=N)


        def budget(*args):
            i = int(self.income.get())
            r = int(self.rent.get())
            s = int(self.shopping.get())
            sb = int(self.subscription.get())

            ir = i - r
            iss = ir - s
            result = iss - sb
            self.Total.set(result)

        root.bind("<Return>", budget)



GUI(root)
root.mainloop()
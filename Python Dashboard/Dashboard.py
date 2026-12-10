import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
from Data import sales_data,inventory_data,product_data,sales_year_data


plt.rcParams["axes.prop_cycle"] = plt.cycler(
    color=["#4C2A85", "#BE96FF", "#957DAD", "#5E366E", "#A98CCC"])


# Chart 1: Bar chart of sales data
fig1, ax1 = plt.subplots()
ax1.bar(sales_data.keys(), sales_data.values())
ax1.set_title("Sales by Product")
ax1.set_xlabel("Product")
ax1.set_ylabel("Sales")
# plt.show()

#chart 2:Horizondal bar chart of inventory data
fig2,ax2=plt.subplots()
ax2.barh(list(inventory_data.keys()), inventory_data.values())
ax2.set_title("Inventory By Product")
ax2.set_xlabel("Sales")
ax2.set_ylabel("Product")
# plt.show()

#chart 3 :circle chart of product data

fig3,ax3 = plt.subplots()
ax3.pie(product_data.values(), labels = product_data.keys(), autopct='%1.1f%%')
ax3.set_title("Product Breakdown")
#plt.show()

# chart : 4: Line chart of sales by year 
fig4, ax4 = plt.subplots()
ax4.plot(list(sales_year_data.keys()),list(sales_year_data.values()))


#Create a window and add charts

root = tk.Tk()
root.title("Dashboard")
root.state('zoomed')

side_frame=tk.Frame(root, bg="#4C2A85")
side_frame.pack(side="left" ,fill="y")

label = tk.Label(side_frame, text="Dashboard", bg="#4C2A85", fg="#FFF", font=25)
label.pack(pady=50,padx=20)


charts_frame=tk.Frame(root)
charts_frame.pack()

upper_frame = tk.Frame(charts_frame)
upper_frame.pack(fill="both", expand=True)

canvas1 = FigureCanvasTkAgg(fig1,upper_frame)
canvas1.draw()
canvas1.get_tk_widget().pack(side="left",fill="both",expand=True)

canvas2 = FigureCanvasTkAgg(fig2,upper_frame)
canvas2.draw()
canvas2.get_tk_widget().pack(side="left",fill="both",expand=True)

lower_frame = tk.Frame(root)
lower_frame.pack(fill="both", expand=True)

canvas3 = FigureCanvasTkAgg(fig3,lower_frame)
canvas3.draw()
canvas3.get_tk_widget().pack(side="left",fill="both",expand=True)

canvas4 = FigureCanvasTkAgg(fig4,lower_frame)
canvas4.draw()
canvas4.get_tk_widget().pack(side="left",fill="both",expand=True)

root.mainloop()

import matplotlib.pyplot as plt

students = ["Romi", "Aman", "Mahira", "Tasleem"]
hours = [4, 8, 10, 12]
# Create line plot
plt.plot(hours, students, color='pink', linewidth=3, linestyle='-', marker='o', markersize=10)

plt.title("Student Study Hours")
plt.xlabel("Student Names")
plt.ylabel(" Study Hours")
#Displaychart
plt.show()
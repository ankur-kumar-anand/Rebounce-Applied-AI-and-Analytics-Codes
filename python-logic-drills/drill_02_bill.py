# Drill 2: splits a restaurant bill with a tip.

total_bill=2847
tip=0.1*total_bill
new_total=(total_bill+tip)

print("Total with tip : ",round(new_total,2))
each_pays=(new_total/4)
print("Each pays: ",round(each_pays,2))
print("Each pays (whole rupees) : ",int(new_total//4))

# Expected:
# Total with tip: 3131.7
# Each pays: 782.93
# Each pays (whole rupees): 782

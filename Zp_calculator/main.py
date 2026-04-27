working_hr =  float(input('Скільки годин відпрацьовано в тиждень?:\n'))
rate = float(input('What is your rate for hour?:\n'))
if working_hr <=40:
    zp = working_hr * rate
else:
    zp = ((working_hr -40) * rate * 1.5) + (40 * rate)
print(f"Your weekly salary is {zp:.2f}")
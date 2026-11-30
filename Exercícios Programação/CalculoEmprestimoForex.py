loanAmount = 10000
loanMonths = 24
loanInterest = 7.5 / 100
loanInstallment = loanAmount * loanInterest * (1 + loanInterest)**loanMonths / ((1 + loanInterest)**loanMonths - 1)
quantityLoansPaidMonth = 1 + 1

loanTotal = 0
#advancedLoanInstallment = 0
totalMonths = loanMonths

#for i in range(loanMonths//quantityLoansPaidMonth):
#    currentMonth = i + 1
#    advancedMonth = totalMonths - currentMonth
#    totalMonths -= 1    
#    
#    advancedLoanInstallment = loanInstallment / (1 + loanInterest)**(advancedMonth)
#    loanTotal += loanInstallment + advancedLoanInstallment
#    
#    print(f"Total: {loanTotal:.2f} -- Current Installment ({currentMonth}): {loanInstallment:.2f} -- Advanced Installments ({advancedMonth}): {advancedLoanInstallment:.2f}")

def calcLoanInstallment (month: int) -> float:
    installment = loanInstallment / (1 + loanInterest)**(month)
    return installment

def calcAdvancedInstallments (monthNotPaid: int) -> (float, int):
    sum = 0
    for months in range(1, quantityLoansPaidMonth):
        sum += calcLoanInstallment(monthNotPaid - months)   
        monthNotPaid -= 1
    return (monthNotPaid, sum)

if (loanMonths%quantityLoansPaidMonth != 0): 
    counter = loanMonths//quantityLoansPaidMonth
else: 
    counter = loanMonths//quantityLoansPaidMonth
    
for i in range(counter):
    currentMonth = i + 1
    totalMonths, advancedLoans = calcAdvancedInstallments(totalMonths)
    
    monthTotalInstallment = advancedLoans + loanInstallment
    
    loanTotal += monthTotalInstallment
    
    print(f"{currentMonth:2d} + {totalMonths+quantityLoansPaidMonth-1:2d} || {monthTotalInstallment:.2f} || {advancedLoans:.2f} || {loanTotal:.2f}")
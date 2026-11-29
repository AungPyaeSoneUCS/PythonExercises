qty=5
price=2000
is_regular_customer=False
rdiscount_rate=0.2

discount_rate=0.1
total_cost=qty * price


if is_regular_customer :
    discount=total_cost * rdiscount_rate
    #total_cost=total_cost -discount
else:
    discount=total_cost * discount_rate
    #total_cost=total_cost -discount

finaltotal_cost=total_cost -discount
print(f'Total Cost: {total_cost}')
print(f'Discount price : {discount}')
print(f'Final Total cost: {finaltotal_cost}')

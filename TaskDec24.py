''' Question 1: EV Charging Station Calculator

**Problem Statement:**

Write a Python program to calculate the charging cost of an electric vehicle based on the battery capacity, current battery percentage, and charging station type.

Requirements:

1. Take battery capacity in kWh, current battery percentage, and charging station type (`Normal`, `Fast`, or `Ultra`) as input.
2. Calculate the energy required to charge the battery to 100%.
3. Charging rates per kWh:
   - Normal: â‚¹8
   - Fast: â‚¹12
   - Ultra: â‚¹16
4. If the required energy is more than 40 kWh, apply an additional service charge of â‚¹150.
5. If the battery is already at 100%, display `"Battery is already fully charged."`
6. Display the energy required, charging cost, service charge, and final amount.'''


batter_capaciy=float(input("Enter battery capacity in kwh: "))
current_percentage=float(input("Enter current percentage: "))
station_type=input("Enter charging station type: (Normal,Fast or Ultra)")

if current_percentage <0 or current_percentage >100 or batter_capaciy <=0:
    print("Invalid Battery Details.")

elif current_percentage == 100:
    print("Battery is already fully charged.")

else:
    required_energy= batter_capaciy * (100-current_percentage) / 100

    rate=0

    if station_type == 'Normal':
        rate=8
    elif station_type == 'Fast':
        rate=12
    elif station_type == 'Ultra':
        rate=16
    else:
        rate=0
        print("Invalid Station Type")

    if rate>0:
        charging_cost = required_energy*rate
        service_charge=0
        if required_energy>40:
            service_charge=150
        
        final_amount=charging_cost+service_charge

        print('Energy required: ',required_energy,'kwh')
        print('Charging cost: Rs.',charging_cost)
        print('Service Charge: Rs.',service_charge)
        print('Final Amount: RS.',final_amount)



# **Question 2: Water Tank Supply Management**

'''**Problem Statement:**

Write a Python program to calculate the water supply cost for a building based on tank capacity, current water level, and water supply type.

Requirements:

1. Take tank capacity in litres, current water level in litres, and supply type (`Regular` or `Emergency`) as input.
2. Calculate the quantity of water required to fill the tank.
3. Water supply rates:
   - Regular: â‚¹0.50 per litre
   - Emergency: â‚¹1.20 per litre
4. If the required water is more than 5,000 litres, apply a 10% discount on the water cost.
5. If the tank is already full, display `"No water required."`
6. If the current water level exceeds the tank capacity, display `"Invalid water level."`
7. Display the required water quantity, original cost, discount, and final cost.'''


tank_capacity=float(input("Enter tank capacity in litres: "))
current_lavel=float(input("Enter current water level in litres: "))
supply_type=input("Enter supply type (Regular/Emergency): ")

if tank_capacity <= 0 or current_lavel <0:
    print("Invalid Tank Details. ")
elif current_lavel >tank_capacity:
    print("Invalid water level.")
elif current_lavel==tank_capacity:
    print("No water required. ")
else:
    required_water=tank_capacity-current_lavel

    rate=0

    if supply_type == "Regular":
        rate=0.50
    elif supply_type == "Emergency":
        rate=1.20
    else:
        print("Invalid Type")

    if rate > 0:
        original_cost=required_water*rate
        discount=0

        if required_water > 5000:
            discount=original_cost*0.10
        final_cost=original_cost-discount

        print("Required Water",required_water,'litres')
        print("Original Cost:",original_cost)
        print("Discount:",discount)
        print('Final Cost',final_cost)

# **Question 3: Mobile Data Plan Calculator**

'''**Problem Statement:**

Write a Python program to calculate the monthly internet charges based on data consumption and the selected network plan.

Requirements:

1. Take the monthly data usage in GB and plan type (`Basic`, `Standard`, or `Premium`) as input.
2. Apply the following plan rules:

| Plan     | Included Data | Monthly Charge |
| -------- | ------------- | -------------- |
| Basic    | 20 GB         | â‚¹199           |
| Standard | 50 GB         | â‚¹399           |
| Premium  | 100 GB        | â‚¹699           |

3. If usage exceeds the included data limit, charge â‚¹10 for every additional GB.
4. If usage exceeds the plan limit by more than 20 GB, apply an additional penalty of â‚¹100.
5. If data usage is negative, display `"Invalid data usage."`
6. Display the plan charge, extra data charges, penalty, and total payable amount.

Assume data usage can be entered in whole numbers only.'''


data_usage=int(input("Enter monthly data usage in GB: "))
plan_type=input("Enter plan type (Basic/Standard/Premium): ")

if data_usage<0:
    print("Invalid data usage.")
else:
    if plan_type == "Basic":
        included_data=20
        plan_charge=199
    elif plan_type == "Standard":
        included_data=50
        plan_charge=399
    elif plan_type=='Premium':
        included_data=100
        plan_charge=699
    else:
        included_data=0
        plan_charge=0
        print("invalid plan type")

    if plan_charge>0:
        extra_data=0
        extra_charge=0
        penalty=0

        if data_usage > included_data:
            extra_data=data_usage-included_data
            extra_charge=extra_data*10

        if extra_data>20:
            penalty=100

        total_amt=plan_charge+extra_charge+penalty

        print("plan chages:",plan_charge)
        print("Extra data:",extra_data,"GB")
        print("Extra data charges:",extra_charge)
        print("penalty:",penalty)
        print("Total amount:",total_amt)

# **Question 4: 3D Printing Cost Estimator**

'''**Problem Statement:**

A 3D printing shop charges customers according to the material required and printing duration. Write a Python program to calculate the total printing cost.

Requirements:

1. Take material weight in grams, printing time in hours, and material type (`PLA`, `ABS`, or `Resin`) as input.
2. Material rates per gram:
   - PLA: â‚¹2
   - ABS: â‚¹3
   - Resin: â‚¹5
3. Machine usage charge is â‚¹30 per printing hour.
4. If material weight exceeds 500 grams, apply a 12% discount on the material cost.
5. If printing time exceeds 10 hours, add a machine maintenance fee of â‚¹200.
6. If material weight or printing time is zero or negative, display `"Invalid printing details."`
7. Display the material cost, discount, machine charge, maintenance fee, and final cost.'''


material_weight=float(input("Enter material weight in grams:"))
printing_time=float(input("Entering printing in hours:"))
material_type=input("Enter material type (PLA/ABS/Resin): ")

if material_weight <= 0 or printing_time <= 0:
    print("Invalid printing details")
else:
    rate=0

    if material_type == "PLA":
        rate=2
    elif material_type=="ABS":
        rate=3
    elif material_type=='Resin':
        rate=5
    else:
        print("Invalid material type")

    if rate>0:
        material_cost=material_weight*rate

        discount=0

        if material_weight>500:
            discount=material_cost*0.12

        machine_charge=printing_time*30
        maintenance_fees=0
        if printing_time>10:
            maintenance_fees=200

        final_cost=material_cost-discount+machine_charge+maintenance_fees

        print("Material cost:",material_cost)
        print("Discount:",discount)
        print("Machine charge:",machine_charge)
        print("maintenance fees:",maintenance_fees)
        print("Final cost:",final_cost)


# **Question 5: Cloud Storage Cost Calculator**

'''**Problem Statement:**

Write a Python program to calculate the monthly cloud storage cost based on storage usage and subscription type.

Requirements:

1. Take storage usage in GB and subscription type (`Personal`, `Professional`, or `Business`) as input.
2. Apply the following subscription rules:

| Subscription | Included Storage | Monthly Charge |
| ------------ | ---------------- | -------------- |
| Personal     | 50 GB            | â‚¹99            |
| Professional | 200 GB           | â‚¹299           |
| Business     | 1,000 GB         | â‚¹999           |

3. If storage usage exceeds the included limit, charge â‚¹3 per additional GB.
4. If total storage usage exceeds 500 GB, add a one-time backup fee of â‚¹250 for that month.
5. If storage usage is negative, display `"Invalid storage usage."`
6. Display the subscription charge, extra storage charge, backup fee, and final monthly amount.'''



storage_usage=float(input("Enter storage usage in GB: "))
subscription_type=input("Enter subscriptuon type (Personal/Professional/Business): ")

if storage_usage < 0:
    print("Invalid storage usage.")
else:
    if subscription_type=='Personal':
        include_storage=50
        subscription_charge=99
    elif subscription_type == 'Professional':
        include_storage=200
        subscription_charge=299
    elif subscription_type=='Business':
        include_storage=1000
        subscription_charge=999
    else:
        include_storage=0
        subscription_charge=0
        print("Invalid subscription type: ")
    if subscription_charge>0:
        extra_storage=0
        extra_charge=0
        backup_fee=0

        if storage_usage>include_storage:
            extra_storage=storage_usage-include_storage
            extra_charge=extra_storage*3

        if storage_usage>500:
            backup_fee=250

        final_amount=subscription_charge+extra_charge+backup_fee

        print("Subscription Charge:",subscription_charge)
        print("Extra storage",extra_storage,'GB')
        print("Extra storage charge",extra_charge)
        print("Backup fee",backup_fee)
        print("Final monthly amt",final_amount)

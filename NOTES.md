## Dec 19, 2026

- Project start
- Creation of project structure

## Dec 20, 2026

- Actual development
- Main focuses for now would be on: Core
    - models.py
    - schema.sql
- Going to create practice.py for personal experiments
- Next: type out possible expense examples in practice.py
- Stuck:

I've created a plan for the project so far today:

- I want it to log my expenses
- I want it to log my income
- I want to be able to monitor my expenses against a budget in which both weekly and monthly exist
- It should be able to keep track of time and dates
- It should also be able to categorize my expenses
- It should be able to follow the 50/30/20 rule (50% on needs, 30% on wants, 20% on savings)
- It should be able to monitor my expenses against whether its a need or a want
- It should also be able to keep track of whether savings has already been taking account for in the budget. This means that there should be a boolean for if the savings was already been completed for the week.
- And lastly for the inital plan, it should be able to store these data using a database so it saves when the session closes.

Now I want to categorize these based on what could be done first. So I want to order the features.

1. Create a Homescreen or a landing for the program first
2. Logging Expenses, Income, and Calculation of Budget based on either a weekly income or monthly income (the user chooses).
3. Being able to keep track of time.
4. The ability to categorize the expenses. By default there would be two: Category, Need or Want
5. Implementation of the 50/30/20 rule. (50% on needs, 30% on wants, 20% on savings)
6. Being able to check whether Savings has already been taken accounted for in the month. This means the program should display the savings amount due for the month as well.
7. Implementation of a database.

### Plan

- [x] 1. Menu / landing screen
- [x] 2. Log expenses (amount + date), print the total
- [x] 3. Log income
- [ ] 4. Budget from weekly or monthly income (user chooses)
- [ ] 5. Dates: filter by week / month
- [ ] 6. Categories: category + need/want
- [ ] 7. 50/30/20 rule
- [ ] 8. Savings check + savings amount due for the month
- [ ] 9. Database

## December 22, 2026

- Finish implementing the 3rd step of the inital plan.

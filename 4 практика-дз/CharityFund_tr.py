from CharityFund import CharityFund

cf = CharityFund()
cf.register_donor("DON-1", 2000)
cf.register_donor("DON-2", 1500)
cf.accept_donation("DON-1", 500)
cf.distribute_funds("DON-2", 600)
cf.check_donor_balance("DON-1")
cf.check_donor_balance("DON-2")
cf.distribute_funds("DON-2", 1000)
cf.check_donor_balance("DON-99")
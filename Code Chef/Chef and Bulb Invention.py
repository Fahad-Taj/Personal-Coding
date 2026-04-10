def chef_and_bulb_invention(n, p, k):
    if k >= n:
        return p + 1
    
    divisions = (n - 1) // k 
    
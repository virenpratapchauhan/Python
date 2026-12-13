COMMONLY USED FUNCTIONS
-----------------------
random.random()             -> Float from 0.0 up to (but not including) 1.0
random.randint(a, b)        -> Integer from a to b, including both
random.randrange(...)       -> Random value selected like range()
random.uniform(a, b)        -> Random floating-point number
random.choice(sequence)     -> One random item
random.choices(..., k=n)    -> n random selections; repeats are allowed
random.sample(..., k=n)     -> n unique selections
random.shuffle(list)        -> Shuffles the original list
random.seed(value)          -> Sets the generator's starting point
random.getstate()           -> Saves the generator state
random.setstate(state)      -> Restores a saved state
random.getrandbits(k)       -> Random integer made from k bits
random.randbytes(n)         -> n random bytes

DISTRIBUTION FUNCTIONS
----------------------
random.triangular(low, high, mode)
random.betavariate(alpha, beta)
random.expovariate(lambd)
random.gammavariate(alpha, beta)
random.gauss(mu, sigma)
random.lognormvariate(mu, sigma)
random.normalvariate(mu, sigma)
random.vonmisesvariate(mu, kappa)
random.paretovariate(alpha)
random.weibullvariate(alpha, beta)

BEGINNER TIP
------------
Start by learning these six first:
1. randint()
2. choice()
3. choices()
4. sample()
5. shuffle()
6. random()

Then practise seed(), uniform(), and the distribution functions later.

SECURITY WARNING
----------------
Do not use random for passwords, OTPs, authentication tokens, or secret keys.
For those tasks, learn Python's secrets module.
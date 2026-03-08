import csv

def subset_sum(nums, target):
    n = len(nums)

    dp = [[False]*(target+1) for _ in range(n+1)]

    for i in range(n+1):
        dp[i][0] = True

    for i in range(1, n+1):
        for j in range(1, target+1):

            if nums[i-1] > j:
                dp[i][j] = dp[i-1][j]
            else:
                dp[i][j] = dp[i-1][j] or dp[i-1][j-nums[i-1]]

    return dp[n][target]


numbers = []
target = 0

with open('dataset.csv') as file:
    reader = csv.reader(file)
    for row in reader:
        numbers = list(map(int, row[:-1]))
        target = int(row[-1])

result = subset_sum(numbers, target)

print("Numbers:", numbers)
print("Target:", target)

if result:
    print("Subset with target sum exists.")
else:
    print("No subset found.")
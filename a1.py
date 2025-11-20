# program to find the max profit you can get from buying and selling stock.you are given an array with stock price for seven days, and you can buy and sell any day

def calculateprofits(arr,arr_size):

  profit = 0
  for i in range(1, arr_size):

    # if the current element is greater than last element then we will but the previous day and sell it the current day.
    if arr[i] > arr[i-1]:

      # calculate profit
      profit += arr[i] - arr[i-1]#229+78+488=795


  return profit

# prices for 7 days 
prices = [635,864,247,325,257,745,245]

profit = calculateprofits(prices,len(prices))
print("Max profit: ",profit)

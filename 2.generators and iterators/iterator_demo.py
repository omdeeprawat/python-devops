my_list = ['apple', 'banana', 'cherry']
for food in my_list:
  for food2 in my_list:
    if food == food2:
      print(f"skipping duplicate food: {food}")
      continue
    print(f"cooking {food} with {food2}")


class CountToIterator:
  def __init__(self, max_value):
    self.max = max_value
    self.current = 1

  def __iter__(self):
    return self

  def __next__(self):
    if self.current <= self.max:
      val = self.current
      self.current += 1
      return val 
    else:
      raise StopIteration
      

counter = CountToIterator(5)

for count in counter:
  print(count)  

  
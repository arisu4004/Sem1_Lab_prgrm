import heapq

class Node:
    # Leaf node
    def __init__(self, d, i, left=None, right=None):
        # frequency
        self.data = d         
        # smallest original index in subtree
        self.index = i  
        self.left = left
        self.right = right

def preOrder(root, ans, curr):
    if root is None:
        return
    # Leaf node represents a character.
    if root.left is None and root.right is None:
        # single character case
        if curr == "":
            curr = "0" 
        ans.append(curr)
        return
    preOrder(root.left, ans, curr + '0')
    preOrder(root.right, ans, curr + '1')

def huffmanCodes(s, freq):
    n = len(s)
    if n == 0:
        return []
        
    # Min heap for Node class.
    pq = []
    for i in range(n):
        # include index
        tmp = Node(freq[i], i) 
        heapq.heappush(pq, (tmp.data, tmp.index, tmp))
        
    # single character
    if n == 1:
        return ["0"]
        
    # Construct Huffman tree.
    while len(pq) >= 2:
        # Left node
        f1, i1, l = heapq.heappop(pq)  
        # Right node
        f2, i2, r = heapq.heappop(pq)    
        # internal node with freq + index   
        newNode = Node(l.data + r.data, min(l.index, r.index), l, r) 
        heapq.heappush(pq, (newNode.data, newNode.index, newNode))
        
    root = pq[0][2]
    ans = []
    preOrder(root, ans, "")
    return ans


print("Choose input mode:")
print("1. Enter custom characters and frequencies manually")
print("2. Enter a string ")

choice = input("Enter choice (1 or 2): ").strip()

s = []
freq = []

if choice == "1":
    # Manual entry mode
    raw_chars = input("Enter characters separated by space (e.g., a b c d e f): ").split()
    s = raw_chars
    print("Enter corresponding frequencies separated by space:")
    freq = list(map(int, input().split()))
    
    if len(s) != len(freq):
        print("Error: The number of characters and frequencies must match.")
        exit()
        
elif choice == "2":
    # String processing mode
    text = input("Enter the string to encode: ")
    # Count frequency of each character
    counts = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
        
    s = list(counts.keys())
    freq = list(counts.values())
    print(f"\nExtracted Characters: {s}")
    print(f"Extracted Frequencies: {freq}\n")
else:
    print("Invalid choice.")
    exit()

# Generate codes
ans = huffmanCodes(s, freq)

# Display results mapping each character to its code
print("\nGenerated Huffman Codes:")
for i in range(len(s)):
    print(f"'{s[i]}': {ans[i]}")
class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


# 1. Function to build a Left-Skewed Tree from a list of values
def build_left_skewed_tree(values):
    if not values:
        return None
    
    # Sort descending so the largest value becomes the root,
    # ensuring elements only branch to the left.
    values = sorted(values, reverse=True)
    root = TreeNode(values[0])
    current = root
    
    for val in values[1:]:
        current.left = TreeNode(val)
        current = current.left
        
    return root


# 2. Function to build a Height-Balanced BST from a sorted array
def build_height_balanced_tree(values):
    if not values:
        return None
    
    # Pick the middle element as root to ensure height balance
    mid = len(values) // 2
    root = TreeNode(values[mid])
    
    root.left = build_height_balanced_tree(values[:mid])
    root.right = build_height_balanced_tree(values[mid + 1:])
    
    return root


# 3. Search function that counts comparisons
def search_with_comparisons(root, target):
    comparisons = 0
    current = root
    
    while current:
        comparisons += 1
        if current.val == target:
            return True, comparisons
        elif target < current.val:
            current = current.left
        else:
            current = current.right
            
    return False, comparisons


# --- Execution and Verification ---
#data = [10, 20, 30, 40, 50]
data= list(map(int,input("Enter the numbers one by one separated by spaces: ").split()))

# Construct Trees
skewed_root = build_left_skewed_tree(data)
balanced_root = build_height_balanced_tree(data)

# Targets to search
targets = list(map(int,input("Enter the targets one by one: ").split()))

print("--- Search Comparison Results ---")
for target in targets:
    _, skewed_comp = search_with_comparisons(skewed_root, target)
    _, balanced_comp = search_with_comparisons(balanced_root, target)
    
    print(f"Target Value: {target}")
    print(f"  Left-Skewed Tree Comparisons   : {skewed_comp}")
    print(f"  Height-Balanced Tree Comparisons: {balanced_comp}\n")
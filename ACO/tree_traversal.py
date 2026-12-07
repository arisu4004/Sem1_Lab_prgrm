class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# --- Traversal Functions ---

def preorder_traversal(root):
    """Preorder: Root -> Left -> Right"""
    if not root:
        return []
    result, stack = [], [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result


def inorder_traversal(root):
    """Inorder: Left -> Root -> Right"""
    result, stack = [], []
    curr = root
    while curr or stack:
        while curr:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        result.append(curr.val)
        curr = curr.right
    return result


def postorder_traversal(root):
    """Postorder: Left -> Right -> Root (via Reversed Modified Preorder)"""
    if not root:
        return []
    result, stack = [], [root]
    while stack:
        node = stack.pop()
        result.append(node.val)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return result[::-1]


# --- Helper Tree Construction Functions ---

def build_tree_level_order(raw_input: str) -> TreeNode:

    clean_str = raw_input.replace(',', ' ')
    tokens = clean_str.split()
    
    if not tokens or tokens[0].lower() in ('none', 'null', 'n'):
        return None

    # Helper parser for integer or string values
    def parse_val(token):
        try:
            return int(token)
        except ValueError:
            return token

    root = TreeNode(parse_val(tokens[0]))
    queue = [root]
    i = 1

    while queue and i < len(tokens):
        curr = queue.pop(0)

        # Process Left Child
        if i < len(tokens):
            if tokens[i].lower() not in ('none', 'null', 'n'):
                curr.left = TreeNode(parse_val(tokens[i]))
                queue.append(curr.left)
            i += 1

        # Process Right Child
        if i < len(tokens):
            if tokens[i].lower() not in ('none', 'null', 'n'):
                curr.right = TreeNode(parse_val(tokens[i]))
                queue.append(curr.right)
            i += 1

    return root



user_input = input("\nEnter tree data: ").strip()

if not user_input:
    print("\nNo input provided. Exiting.")
    exit()

# Build Tree
root = build_tree_level_order(user_input)

# Execute Traversals
preorder_res = preorder_traversal(root)
inorder_res = inorder_traversal(root)
postorder_res = postorder_traversal(root)
# Display Result
print(f"  Preorder  (Root->Left->Right) : {preorder_res}")
print(f"  Inorder   (Left->Root->Right) : {inorder_res}")
print(f"  Postorder (Left->Right->Root) : {postorder_res}")

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 构造测试树
root = TreeNode(1)
root.right = TreeNode(2)
root.right.left = TreeNode(3)

# 1.递归前序
def preorder_recur(node, res):
    if not node:
        return
    res.append(node.val)
    preorder_recur(node.left, res)
    preorder_recur(node.right, res)
res=[]
preorder_recur(root,res)
print("1.递归前序：",res)

# 2.递归中序
def inorder_recur(node, res):
    if not node:
        return
    inorder_recur(node.left,res)
    res.append(node.val)
    inorder_recur(node.right,res)
res=[]
inorder_recur(root,res)
print("2.递归中序：",res)

#3.递归后序
def postorder_recur(node, res):
    if not node:
        return
    postorder_recur(node.left,res)
    postorder_recur(node.right,res)
    res.append(node.val)
res=[]
postorder_recur(root,res)
print("3.递归后序：",res)

#4.非递归前序
def preorder_stack(root):
    res=[]
    if not root: return res
    stack=[root]
    while stack:
        n=stack.pop()
        res.append(n.val)
        if n.right: stack.append(n.right)
        if n.left: stack.append(n.left)
    return res
print("4.非递归前序：",preorder_stack(root))

#5.非递归中序
def inorder_stack(root):
    res=[]
    stack=[]
    cur=root
    while cur or stack:
        while cur:
            stack.append(cur)
            cur=cur.left
        cur=stack.pop()
        res.append(cur.val)
        cur=cur.right
    return res
print("5.非递归中序：",inorder_stack(root))

#6.非递归后序（双栈）
def postorder_stack(root):
    if not root: return []
    s1=[root]
    s2=[]
    while s1:
        n=s1.pop()
        s2.append(n)
        if n.left: s1.append(n.left)
        if n.right: s1.append(n.right)
    res=[]
    while s2:
        res.append(s2.pop().val)
    return res
print("6.非递归后序：",postorder_stack(root))

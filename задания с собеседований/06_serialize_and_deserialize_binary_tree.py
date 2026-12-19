class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


class Codec:
    def serialize(self, root):
        data = []
        stack = [root]
        while stack:
            node = stack.pop()
            if node is None:
                data.append("#")
            else:
                data.append(str(node.val))
                stack.append(node.right)
                stack.append(node.left)
        return ",".join(data)

    def deserialize(self, data):
        # Если читать с конца, оба поддерева уже готовы к моменту чтения корня.
        stack = []
        for value in reversed(data.split(",")):
            if value == "#":
                stack.append(None)
            else:
                node = TreeNode(int(value))
                node.left = stack.pop()
                node.right = stack.pop()
                stack.append(node)
        return stack.pop()

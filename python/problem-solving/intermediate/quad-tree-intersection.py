"""
LeetCode 558 - Logical OR of Two Binary Grids Represented as Quad-Trees

The Node class is provided by LeetCode.
"""


class Solution:
    def intersect(self, quadTree1, quadTree2):
        # If either region is entirely 1, the OR result is entirely 1.
        if quadTree1.isLeaf and quadTree1.val:
            return quadTree1

        if quadTree2.isLeaf and quadTree2.val:
            return quadTree2

        # If the first tree is a leaf containing 0, the result is the second tree.
        if quadTree1.isLeaf:
            return quadTree2

        # If the second tree is a leaf containing 0, the result is the first tree.
        if quadTree2.isLeaf:
            return quadTree1

        # Both nodes are internal, so combine their four corresponding regions.
        top_left = self.intersect(quadTree1.topLeft, quadTree2.topLeft)
        top_right = self.intersect(quadTree1.topRight, quadTree2.topRight)
        bottom_left = self.intersect(quadTree1.bottomLeft, quadTree2.bottomLeft)
        bottom_right = self.intersect(quadTree1.bottomRight, quadTree2.bottomRight)

        # If all four children are equal-valued leaves, merge them into one leaf.
        children = [top_left, top_right, bottom_left, bottom_right]

        if all(child.isLeaf for child in children):
            first_value = children[0].val

            if all(child.val == first_value for child in children):
                return Node(first_value, True)

        return Node(
            True,
            False,
            top_left,
            top_right,
            bottom_left,
            bottom_right
        )

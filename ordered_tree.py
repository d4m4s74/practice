import inspect
class Ordered_Tree:
    children = 0
       
    def calculate_children(self):
        children = 0
        if self.left != None:
            children += 1
            children += self.left.calculate_children()
        if self.right != None:
            children += 1
            children += self.right.calculate_children()
        self.children = children
        return children
        
    def calculate_last(self):
        last = None
        depth = 0
        if not self.left and not self.right:
            self.last = None
            return None, 0
        elif self.left and not self.right:
            self.last = self
            return self, 1
        else:
            llast, ldepth = self.left.calculate_last()
            rlast, rdepth = self.right.calculate_last()
            if not llast and not rlast:
                last = self
                depth = 1
            elif ldepth > rdepth or not rlast:
                last = llast
                depth = ldepth
            else:
                last = rlast
                depth = rdepth
        self.last = last
        return last, depth+1
        
    def check_full(self):
        if not self.left and not self.right:
            return True
        elif self.left and not self.right:
            return False
        else:
            return self.left.children == self.right.children
            
    def insert(self, value):
        last = None
        if self.value == None:
            self.value = value
            return 
        elif self.left == None:
            self.left = Ordered_Tree(value, comparison=self.compare, parent=self)
            last = self
        elif self.right == None:
            self.right = Ordered_Tree(value, comparison=self.compare, parent=self)
            last = self
        else:
            if not self.left.check_full():
                last = self.left.insert(value)
            elif not self.left.check_full():
                last = self.right.insert(value)
            elif self.left.children == self.right.children:
                last = self.left.insert(value)
            else:
                last = self.right.insert(value)
        if self.left and self.compare(self.left.value, self.value):
            self.left.value, self.value = self.value, self.left.value
        if self.right and self.compare(self.right.value, self.value):
            self.right.value, self.value = self.value, self.right.value
        if self.left and self.right and self.compare(self.right.value, self.left.value):
            self.left.value, self.right.value = self.right.value, self.left.value        
        self.children += 1
        self.last = last
        return last
        
    def push(self, value):
        self.insert(value)
        
    def bubble(self):
        if self.left:
            if self.compare(self.left.value, self.value):
                self.value, self.left.value = self.left.value, self.value
                if self.right and self.compare(self.right.value, self.left.value):
                    self.left.value, self.right.value = self.right.value, self.left.value
                    self.right.bubble()
                self.left.bubble()
                
    def delete(self):
        if not self.left and not self.right:
            self.value = None
            return
        elif not self.right:
            if not self.right:
                self.last = self
        if self.last.right:
            self.value = self.last.right.value
            self.last.right = None
        else:
            self.value = self.last.left.value
            self.last.left = None
            self.calculate_last()
            self.calculate_children()
        self.bubble()
        
    def pop(self):
        returnvalue = self.value
        self.delete()
        if returnvalue == None:
            raise IndexError('pop from empty tree')
        return returnvalue
        
    def copy(self, parent=None): #recursive copy
        newtree = Ordered_Tree(self.value, comparison=self.compare)
        newtree.children = self.children
        newtree.parent = parent
        if self.left:
            newtree.left = self.left.copy(newtree)
        if self.right:
            newtree.right = self.right.copy(newtree)
        if not parent:
            newtree.calculate_last()
        return newtree
        

    def print_tree(self):
        if self is None:
            return

        from collections import deque
        q = deque([(self, 0)])  # (node, depth)
        levels = []

        while q:
            node, depth = q.popleft()
            if len(levels) <= depth:
                levels.append([])

            levels[depth].append(node)

            # Only add children if the node exists
            if node:
                q.append((node.left, depth + 1))
                q.append((node.right, depth + 1))

        height = len(levels)
        max_width = 2 ** height - 1

        for depth, level in enumerate(levels):
            gap = max_width // (2 ** (depth + 1))
            line = ""
            branch = ""
            for node in level:
                val_str = str(node.value) if node else " "
                line += " " * gap + val_str + " " * gap

                if depth < height - 1:
                    if node:
                        branch += " " * (gap - 1) + ("/" if node.left else " ") + " " + ("\\" if node.right else " ") + " " * (gap - 1)
                    else:
                        branch += " " * (2 * gap + 1)
            print(line.rstrip())
            if depth < height - 1:
                print(branch.rstrip())
                
    def to_list(self):
        return list(self)    
        
    def from_list(self, values):
        for value in values:
            self.insert(value)
            
    def to_dict(self):
        if self.value == None:
            return None
        tmpdict = {'value': self.value}
        if self.left:
            tmpdict['left']=self.left.to_dict()
        else:
            tmpdict['left']=None
        if self.right:
            tmpdict['right']=self.right.to_dict()
        else:
            tmpdict['right']=None
        return tmpdict
            
    def from_dict(self, values):
        if values == None:
            return
        self.value = values['value']
        if values['left']:
            self.left = Ordered_Tree(comparison=self.compare)
            self.left.from_dict(values['left'])
        if values['right']:
            self.right = Ordered_Tree(comparison=self.compare)
            self.right.from_dict(values['right'])
        
    def __contains__(self, item):
        if self.value == item:
            return True
        elif self.compare(item, self.value):
            return False
        else:
            if self.left and self.left.__contains__(item):
                return True
            elif self.right and self.right.__contains__(item):
                return True
        return False
        
    def find_value(self, value):
        if self.value == value:
            return self
        elif self.compare(value, self.value):
            return None
        elif self.left and value in self.left:
            return self.left.find_value(value)
        elif self.right and value in self.right:
            return self.right.find_value(value)
        else:
            return None
            
    def remove(self, value):
        location = self.find_value(value)
        if location == None:
            raise KeyError(value)
        else:
            if self.last.right:
                location.value = self.last.right.value
                self.last.right = None
            else:
                location.value = self.last.left.value
                self.last.left = None
                self.calculate_last()
            self.calculate_children()
            self.bubble()
            
        
    def __getitem__(self, key): #todo rewrite not to use the list
        if isinstance(key, slice):
            tmp = self.copy()
            start, stop, step = key.indices(len(self))
            print(start, stop, step)
            result = []
            for i in range(stop):
                    result.append(tmp.pop())
            return result[start-min(start,stop):stop-min(start,stop):step]
        tmp = self.copy()
        if key >= len(self):
            raise IndexError("heap index out of range")
        elif key < 0:
            key = len(self) + key
            if key < 0:
                raise IndexError("heap index out of range")
        for i in range(key):
            tmp.delete()
        return tmp.value 
        
    def __iter__(self):
        tmp = self.copy()
        tmplist = []
        while tmp.value != None:
            yield tmp.pop()

    def __len__(self):
        if self.value == None:
            return 0
        else:
            return self.children + 1
            
    def __repr__(self):
        tmpdict = self.to_dict()
        function = inspect.getsourcelines(self.compare)[0][0]
        if "a, b : a < b" in function:
            return "Ordered_Tree(" + repr(tmpdict) + ")"
        elif "lambda" in function:
            function = function.strip().strip(')').split("comparison")[1]
        elif "def" in function:
            function = " =" + function.strip().strip(':)').split("def")[1].split("(")[0]
        return "Ordered_Tree(" + repr(tmpdict) + ", comparison" + function + ")"
        
    def __str__(self):
        import io
        from contextlib import redirect_stdout

        f = io.StringIO()
        with redirect_stdout(f):
            self.print_tree()
        return f.getvalue()
            
    def __init__(self, value = None, parent=None, comparison=None):
        if comparison:
            self.compare = comparison
        else:
            self.compare = lambda a, b : a < b
        self.left = None
        self.right = None
        if isinstance(value, list):
            self.value = None
            self.from_list(value)
        elif isinstance(value,dict):
            self.from_dict(value)
            self.calculate_children()
            self.calculate_last()
        else:
            self.value = value
            self.parent = parent
            self.last=self



exampledict = {'value': 1, 'left': {'value': 2, 'left': {'value': 5, 'left': {'value': 34, 'left': None, 'right': None}, 'right': {'value': 40, 'left': None, 'right': None}}, 'right': {'value': 13, 'left': {'value': 84, 'left': None, 'right': None}, 'right': None}}, 'right': {'value': 2, 'left': {'value': 13, 'left': None, 'right': None}, 'right': {'value': 20, 'left': None, 'right': None}}}


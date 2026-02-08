class EmployeeNode:
    '''
    A class to represent a node in the binary tree.
    Attributes:
        name (str): The name of the employee.
        left (EmployeeNode): The left child node, representing the left subordinate.
        right (EmployeeNode): The right child node, representing the right subordinate.
    '''

    def __init__(self, name):
        """
        Initialize an EmployeeNode with a name and no reports.
        
        Args:
            name (str): The name of the employee
        """
        self.name = name
        self.left = None
        self.right = None


class TeamTree:
    '''
    A class to represent a binary tree for managing a team structure.
    Attributes:
        root (EmployeeNode): The root node of the tree, representing the team lead.
    Methods:
        insert(manager_name, employee_name, side, current_node=None): Inserts a new employee under the specified manager.
        print_tree(node=None, level=0): Prints the tree structure starting from the given node.

    '''
    
    def __init__(self):
        """
        Initialize a TeamTree with no root node.
        """
        self.root = None
    
    def insert(self, manager_name, employee_name, side, current_node=None):
        """
        Recursively insert a new employee under a specific manager.
        
        Args:
            manager_name (str): The name of the manager to insert under
            employee_name (str): The name of the new employee
            side (str): 'left' or 'right' - which side to insert on
            current_node (EmployeeNode): The current node being checked (defaults to root)
        """
       
        if current_node is None:
            current_node = self.root
        
        
        if current_node is None:
            print(f"❌ Error: Tree is empty. Please add a team lead first.")
            return
        
        
        if current_node.name == manager_name:
            
            if side == "left":
                if current_node.left is None:
                    current_node.left = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the LEFT of {manager_name}")
                else:
                    print(f"❌ Error: {manager_name} already has a LEFT report ({current_node.left.name})")
            elif side == "right":
                if current_node.right is None:
                    current_node.right = EmployeeNode(employee_name)
                    print(f"✅ {employee_name} added to the RIGHT of {manager_name}")
                else:
                    print(f"❌ Error: {manager_name} already has a RIGHT report ({current_node.right.name})")
            else:
                print(f"❌ Error: Side must be 'left' or 'right', not '{side}'")
            return
        
        
        if current_node.left is not None:
            self.insert(manager_name, employee_name, side, current_node.left)
           
            if current_node.left.name == manager_name:
                return
        
        
        if current_node.right is not None:
            self.insert(manager_name, employee_name, side, current_node.right)
    
    def print_tree(self, node=None, level=0):
        """
        Recursively print the tree structure with indentation.
        
        Args:
            node (EmployeeNode): The current node to print (defaults to root)
            level (int): The current depth level for indentation
        """
        
        if node is None and level == 0:
            node = self.root
        
        
        if node is None:
            return
        
        
        indent = "    " * level
        print(f"{indent}- {node.name}")
        
        # Recursively print left and right subtrees
        if node.left is not None or node.right is not None:
            self.print_tree(node.left, level + 1)
            self.print_tree(node.right, level + 1)


# Test your code here
if __name__ == "__main__":
    # Test EmployeeNode creation
    print("Testing EmployeeNode:")
    employee_1 = EmployeeNode("John")
    print(f"Name: {employee_1.name}")  # John
    print(f"Left: {employee_1.left}")  # None
    print(f"Right: {employee_1.right}")  # None
    print()
    
    # Test TeamTree initialization
    print("Testing TeamTree initialization:")
    company_directory = TeamTree()
    print(f"Root: {company_directory.root}")  # None
    print()
    
    # Test inserting employees
    print("Testing insert method:")
    company_directory.root = EmployeeNode("Ms. Manager")
    company_directory.insert("Ms. Manager", "Employee #1", "right")
    company_directory.insert("Ms. Manager", "Employee #2", "left")
    print(f"Right employee: {company_directory.root.right.name}")  # Employee #1
    print(f"Left employee: {company_directory.root.left.name}")  # Employee #2
    print()
    
    # Test print_tree
    print("Testing print_tree method:")
    company_directory2 = TeamTree()
    company_directory2.root = EmployeeNode("Jordan")
    company_directory2.insert("Jordan", "Taylor", "right")
    company_directory2.insert("Jordan", "Riley", "left")
    company_directory2.insert("Riley", "Dana", "right")
    company_directory2.insert("Riley", "Morgan", "left")
    company_directory2.print_tree()
    print()


# CLI functionality
def company_directory():
    tree = TeamTree()

    while True:
        print("\n📋 Team Management Menu")
        print("1. Add Team Lead (root)")
        print("2. Add Employee")
        print("3. Print Team Structure")
        print("4. Exit")
        choice = input("Choose an option (1–4): ")

        if choice == "1":
            if tree.root:
                print("⚠️ Team lead already exists.")
            else:
                name = input("Enter team lead's name: ")
                tree.root = EmployeeNode(name)
                print(f"✅ {name} added as the team lead.")

        elif choice == "2":
            manager = input("Enter the manager's name: ")
            employee = input("Enter the new employee's name: ")
            side = input("Should this employee be on the LEFT or RIGHT of the manager? ")
            side = side.lower()
            tree.insert(manager, employee, side)

        elif choice == "3":
            print("\n🌳  Current Team Structure:")
            tree.print_tree()

        elif choice == "4":
            print("Good Bye!")
            break
        else:
            print("❌ Invalid option. Try again.")


"""
By walking through the tree up and down, you look at each node whether it is the one you seek; the manager. 
You hit that manager, you only see whether the left or the right spot is all that you want and place that new employee there.
In the event that you are not at the correct node which is the boss, then you make an insertion call on both the children and continue the procedure until you find what boss you are.  
The most difficult was ensuring that the recursive search node did not miss out on any of the branches or entered any loop.
I was to be on the lookout of instances in which a node was simply absent, so I maintained a record of the occurrence of the insert. 
I also needed to develop desirable error messages whereby one could distinguish between the absence of a boss and one that had been already taken.
Besides, since it is all recursive, I needed to consider the order: scan the current position, then scan left, then scan right.  
Trees can be of great use in mapping hierarchies, i.e. org charts, file systems or decision trees.
Trees provide you with a look up faster by O(log n) when you have a lot of things compared to using a list.
They are ideal in cases where natural parent-child interactions are required, you make range inquiries or the data is maintained in order when adding and removing records.
An example is that B-trees are used to index databases, abstract syntax trees are used to compile, and directories used by OSes are trees.
That hierarchy atmosphere is exactly appropriate in the case of real-world organization structures where everyone is answering to some one.
"""

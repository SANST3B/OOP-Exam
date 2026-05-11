# Code Explanation - Technology Repair Shop

## What This Code Does Simplified:

This program is a simulation of a technology device repair shop (computers and smartphones)

### Main Steps:

1. **Welcome and Input**: 
   - The program welcomes the customer
   - Asks them to choose a device type (computer or phone)
   - Takes customer data (name, device brand, model)

2. **Classes (Classes)**:
   - **RepairItem**: The base class that contains shared information for each repair
     - Time required
     - Cost
     - Customer and device data
     - Repair status (pending or completed)
   
   - **Computer**: A specialized class for computer repairs
     - Repair time: 3 hours
     - Cost: 100 dollars
     - Special operations: system installation and parts cleaning
   
   - **Mobile**: A specialized class for phone repairs
     - Repair time: 1.5 hours
     - Cost: 50 dollars
     - Special operations: screen and battery replacement

3. **Repair Execution**:
   - The program performs the appropriate operations based on device type
   - Displays repair details (customer, device, time, cost)
   - Updates repair status to "completed"
   - Thanks the customer at the end

### Concepts Used:
- ✅ **Inheritance**: Subclasses inherit from the base class
- ✅ **Polymorphism**: Each class has its own operations
- ✅ **Object-Oriented Programming (OOP)**: Using classes and objects

---

## Related Resources:
📂 [Google Drive Folder](https://drive.google.com/drive/folders/1i8ZGkRK9-qPc7uJDawd5EqwAw9ZFnYsv?hl=ar)

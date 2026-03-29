# Logistics / Delivery Optimization System

##  Problem Statement

The objective of this project is to optimize delivery assignments for a logistics system. Given a list of delivery locations with their distance from a warehouse and priority levels (High, Medium, Low), the system must efficiently assign deliveries to multiple agents.

The goal is to:

* Prioritize urgent deliveries
* Minimize delivery delays
* Distribute workload evenly among agents

---

## Project Objectives

* Read delivery data from a CSV file
* Sort deliveries based on priority and distance
* Assign deliveries to 3 agents
* Ensure balanced workload (equal total distance per agent)
* Generate an output delivery plan

---

##  Input Format

The system reads a CSV file (`input.csv`) with the following structure:

| Column Name             | Description                         |
| ----------------------- | ----------------------------------- |
| Location ID             | Unique identifier for each location |
| Distance from warehouse | Distance value (in km)              |
| Delivery Priority       | High / Medium / Low                 |

### Example:

```
Location ID,Distance from warehouse,Delivery Priority
L1,10,High
L2,20,Medium
L3,5,High
```

---

## Approach & Algorithm

### Step 1: Data Reading

* The CSV file is read using the Pandas library.

### Step 2: Priority Mapping

* Delivery priorities are converted into numeric values:

  * High → 1
  * Medium → 2
  * Low → 3

This helps in sorting deliveries efficiently.

### Step 3: Sorting

* Data is sorted based on:

  1. Priority (Highest first)
  2. Distance (Shortest first)

This ensures urgent and nearby deliveries are handled early.

### Step 4: Delivery Assignment (Greedy Algorithm)

* Three delivery agents are initialized.
* For each delivery:

  * Assign it to the agent with the **least total assigned distance**.

This greedy strategy ensures:

* Balanced workload
* Efficient resource utilization

### Step 5: Output Generation

* The assigned deliveries are saved into `output.csv`
* Each row contains:

  * Agent name
  * Assigned Location ID

---

##  Algorithm Used

**Greedy Algorithm**

### Why Greedy?

* Fast and simple
* Works well for load balancing problems
* Minimizes total imbalance dynamically

---

## Output Format

The generated output file (`output.csv`) contains:

| Agent   | Location ID |
| ------- | ----------- |
| Agent_1 | L3          |
| Agent_2 | L7          |
| Agent_3 | L1          |

Additionally, total distance per agent is displayed in the console.

---

## Technologies Used

* Python
* Pandas Library

---

##  How to Run

1. Install dependencies:


pip install pandas


2. Place input file:

input.csv

3. Run the program:

python delivery.py


4. Output generated:


output.csv


---

## 📈 Key Features

* Priority-based delivery handling
* Balanced agent workload
* Simple and efficient implementation
* Scalable for larger datasets

---

## ⚖️ Advantages

* Reduces delivery time for high-priority tasks
* Prevents agent overload
* Easy to implement and extend

---

## 🚧 Limitations

* Does not consider real-world constraints like:

  * Traffic conditions
  * Delivery time windows
  * Vehicle capacity

---

## 📁 Project Files

* `delivery.py` → Main program
* `input.csv` → Input dataset
* `output.csv` → Generated output
* `README.md` → Documentation

---

## Conclusion

This task demonstrates an efficient way to assign delivery tasks using a greedy approach. It ensures that high-priority deliveries are handled first while maintaining a balanced workload among agents.

---
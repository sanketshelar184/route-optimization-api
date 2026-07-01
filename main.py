from fastapi import FastAPI
from typing import List

app = FastAPI()

# A helper function to calculate the straight-line distance between two points
def calculate_distance(point1: List[float], point2: List[float]) -> float:
    # Uses standard distance formula: sqrt((x2-x1)^2 + (y2-y1)^2)
    return ((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)**0.5

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "Send a POST request to /optimize-route with your coordinates to sort them."
    }

@app.post("/optimize-route")
def optimize_route(locations: List[List[float]]):
    """
    Expects a list of coordinates, e.g., [[0.0, 0.0], [4.0, 5.0], [1.0, 2.0]]
    The first coordinate is treated as the starting point (the shop/depot).
    """
    if not locations or len(locations) < 2:
        return {"error": "Please provide a starting point and at least one delivery location."}
        
    # Create a copy of the list so we don't alter the original input data
    unvisited = locations.copy()
    
    # Start the route at the first location (e.g., your warehouse or shop)
    optimized_path = [unvisited.pop(0)] 
    
    # Loop until every single location has been visited
    while unvisited:
        current_position = optimized_path[-1]
        
        # Find the absolute closest next stop out of everything left in the unvisited list
        closest_stop = min(unvisited, key=lambda loc: calculate_distance(current_position, loc))
        
        # Move that stop from 'unvisited' to our 'optimized_path'
        optimized_path.append(closest_stop)
        unvisited.remove(closest_stop)
        
    return {
        "original_count": len(locations),
        "optimized_route": optimized_path
    }
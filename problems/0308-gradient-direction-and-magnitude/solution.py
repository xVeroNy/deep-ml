import numpy as np

def gradient_direction_magnitude(gradient: list) -> dict:
	"""
	Calculate the magnitude and direction of a gradient vector.
	
	Args:
		gradient: A list representing the gradient vector
	
	Returns:
		Dictionary containing:
		- magnitude: The L2 norm of the gradient
		- direction: Unit vector in direction of steepest ascent
		- descent_direction: Unit vector in direction of steepest descent
	"""
	# Your code here
	magnitude = 0
	direction = []
	descent_direction = []

	for i in range(len(gradient)):
		magnitude += gradient[i] ** 2
	magnitude = magnitude ** 0.5
	if magnitude == 0:
        return {'magnitude': 0.0, 'direction': [0.0] * len(gradient), 'descent_direction': [0.0] * len(gradient)}

	for j in range(len(gradient)):
		direction.append(gradient[j]/magnitude)
		descent_direction.append(-direction[j])
	
	return {'magnitude': magnitude, 'direction': direction, 'descent_direction': descent_direction}

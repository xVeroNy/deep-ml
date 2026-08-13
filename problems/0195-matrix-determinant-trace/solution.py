def matrix_determinant_and_trace(matrix: list[list[float]]) -> tuple[float, float]:
	"""
	Compute the determinant and trace of a square matrix.
	
	Args:
		matrix: A square matrix (n x n) represented as list of lists
	
	Returns:
		Tuple of (determinant, trace)
	"""
	# Your code here
	trace = 0

	for i in range(len(matrix)):
		trace += matrix[i][i]
	
	def minor(matrix, j):
		result = []
		for row in matrix[1:]:
			new_row = []
			for k in range(len(row)):
				if k != j:
					new_row.append(row[k])
			result.append(new_row)
		return result

	def det(matrix):
		n = len(matrix)
		total = 0
		if n == 1:
			return matrix[0][0]
		for j in range(n):
			sign = (-1) ** j
			total += sign * matrix[0][j] * det(minor(matrix, j)) 
		return total
	return (det(matrix), trace)
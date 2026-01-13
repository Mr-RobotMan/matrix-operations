#include<pybind11/pybind11.h>
#include<pybind11/stl.h>
#include<vector>


namespace py = pybind11;
#include <iostream>


std::vector<std::vector<double>> matmul(
		const std::vector<std::vector<double>> &A,
		const std::vector<std::vector<double>> &B)
{
	size_t n =A.size();
	size_t m =A[0].size();
	size_t p =B[0].size();

	std::cout << "A columns: " << m << ", B rows: " << B.size() << std::endl;

	if(m!=B.size())
		throw std::runtime_error("Incompatible matrix dimensions");
	

	std::vector<std::vector<double>> res (n, std::vector<double>(p,0.0));

	for(size_t i=0; i<n; i++)
	{
		for(size_t j =0; j<p;j++)
		{
			for(size_t k =0; k<m;k++)
			{
				res[i][j] +=A[i][k]*B[k][j];
			}
		}
	}

	return res;
}


PYBIND11_MODULE(matrixlib, m)
{
	m.def("matmul",&matmul, "Multiply two matrices (A*B)");
}

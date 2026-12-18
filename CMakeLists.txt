cmake_minimum_required(VERSION 3.24)
# Build the pinned upstream sources without modifying the DiffVG checkout.
if(NOT DEFINED CMAKE_CUDA_ARCHITECTURES AND NOT DEFINED ENV{CUDAARCHS})
    set(CMAKE_CUDA_ARCHITECTURES 89)
endif()
if(NOT DEFINED CMAKE_CUDA_COMPILER AND NOT DEFINED ENV{CUDACXX})
    if(DEFINED ENV{CUDA_HOME} AND EXISTS "$ENV{CUDA_HOME}/bin/nvcc")
        set(CMAKE_CUDA_COMPILER "$ENV{CUDA_HOME}/bin/nvcc")
    elseif(EXISTS "/usr/local/cuda-12.4/bin/nvcc")
        set(CMAKE_CUDA_COMPILER "/usr/local/cuda-12.4/bin/nvcc")
    endif()
endif()
project(diffvg LANGUAGES CXX CUDA)
find_package(CUDAToolkit 12.4 REQUIRED)
find_package(Python COMPONENTS Interpreter Development.Module REQUIRED)
find_package(pybind11 CONFIG REQUIRED)

set_source_files_properties(upstream/diffvg.cpp upstream/scene.cpp PROPERTIES LANGUAGE CUDA)
Python_add_library(diffvg MODULE WITH_SOABI
    upstream/atomic.cpp upstream/color.cpp upstream/diffvg.cpp
    upstream/parallel.cpp upstream/scene.cpp upstream/shape.cpp)
target_compile_definitions(diffvg PRIVATE COMPILE_WITH_CUDA)
target_include_directories(diffvg PRIVATE ${CUDAToolkit_INCLUDE_DIRS})
target_link_libraries(diffvg PRIVATE pybind11::module)
set_target_properties(diffvg PROPERTIES CXX_STANDARD 17 CUDA_STANDARD 17
                      CUDA_RUNTIME_LIBRARY Static CXX_VISIBILITY_PRESET hidden)
target_compile_options(diffvg PRIVATE -UNDEBUG)
install(TARGETS diffvg LIBRARY DESTINATION .)

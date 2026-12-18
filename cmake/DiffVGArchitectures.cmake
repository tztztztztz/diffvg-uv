# CMake detects visible devices during CUDA compiler identification. Without a
# GPU (e.g. a container build), ask the compiler for all major architectures.
function(diffvg_architectures output)
    set(${output} all-major PARENT_SCOPE)
    if(NOT CMAKE_CUDA_ARCHITECTURES_NATIVE OR CMAKE_CROSSCOMPILING)
        return()
    endif()

    # Ignore architecture-specific variants such as sm_90a. Keep generic PTX
    # for the oldest target so cached wheels also work on other supported GPUs.
    execute_process(COMMAND "${CMAKE_CUDA_COMPILER}" --list-gpu-code
                    OUTPUT_VARIABLE codes ERROR_QUIET RESULT_VARIABLE result)
    if(NOT result EQUAL 0)
        return()
    endif()
    string(REPLACE "\n" ";" codes "${codes}")
    list(FILTER codes INCLUDE REGEX "^sm_[0-9]+$")
    if(NOT codes)
        return()
    endif()
    list(SORT codes COMPARE NATURAL)
    list(GET codes 0 oldest)
    string(REPLACE "sm_" "" oldest "${oldest}")
    set(targets "${oldest}-virtual")
    foreach(device IN LISTS CMAKE_CUDA_ARCHITECTURES_NATIVE)
        string(REGEX REPLACE "-real$" "" arch "${device}")
        if("sm_${arch}" IN_LIST codes)
            list(APPEND targets "${arch}-real")
        else()
            # The GPU may be newer than nvcc. Don't pass an unknown SM to it.
            return()
        endif()
    endforeach()
    set(${output} "${targets}" PARENT_SCOPE)
endfunction()

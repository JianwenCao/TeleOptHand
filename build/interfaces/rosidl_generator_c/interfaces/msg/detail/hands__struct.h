// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:msg/Hands.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HANDS__STRUCT_H_
#define INTERFACES__MSG__DETAIL__HANDS__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'hands'
#include "interfaces/msg/detail/hand_data__struct.h"

/// Struct defined in msg/Hands in the package interfaces.
typedef struct interfaces__msg__Hands
{
  interfaces__msg__HandData__Sequence hands;
} interfaces__msg__Hands;

// Struct for a sequence of interfaces__msg__Hands.
typedef struct interfaces__msg__Hands__Sequence
{
  interfaces__msg__Hands * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__msg__Hands__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__MSG__DETAIL__HANDS__STRUCT_H_

// generated from rosidl_generator_c/resource/idl__struct.h.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_H_
#define INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_H_

#ifdef __cplusplus
extern "C"
{
#endif

#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>


// Constants defined in the message

// Include directives for member types
// Member 'h'
#include "rosidl_runtime_c/primitives_sequence.h"
// Member 'hand_label'
#include "rosidl_runtime_c/string.h"

/// Struct defined in msg/HandData in the package interfaces.
typedef struct interfaces__msg__HandData
{
  double index;
  double middle;
  double pinky;
  double ring;
  double thumb_yaw;
  double thumb_pitch;
  rosidl_runtime_c__double__Sequence h;
  rosidl_runtime_c__String hand_label;
} interfaces__msg__HandData;

// Struct for a sequence of interfaces__msg__HandData.
typedef struct interfaces__msg__HandData__Sequence
{
  interfaces__msg__HandData * data;
  /// The number of valid items in data
  size_t size;
  /// The number of allocated items in data
  size_t capacity;
} interfaces__msg__HandData__Sequence;

#ifdef __cplusplus
}
#endif

#endif  // INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_H_

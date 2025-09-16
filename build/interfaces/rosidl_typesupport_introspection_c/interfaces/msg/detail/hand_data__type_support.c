// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "interfaces/msg/detail/hand_data__rosidl_typesupport_introspection_c.h"
#include "interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "interfaces/msg/detail/hand_data__functions.h"
#include "interfaces/msg/detail/hand_data__struct.h"


// Include directives for member types
// Member `h`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `hand_label`
#include "rosidl_runtime_c/string_functions.h"

#ifdef __cplusplus
extern "C"
{
#endif

void interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  interfaces__msg__HandData__init(message_memory);
}

void interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_fini_function(void * message_memory)
{
  interfaces__msg__HandData__fini(message_memory);
}

size_t interfaces__msg__HandData__rosidl_typesupport_introspection_c__size_function__HandData__h(
  const void * untyped_member)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return member->size;
}

const void * interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_const_function__HandData__h(
  const void * untyped_member, size_t index)
{
  const rosidl_runtime_c__double__Sequence * member =
    (const rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void * interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_function__HandData__h(
  void * untyped_member, size_t index)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  return &member->data[index];
}

void interfaces__msg__HandData__rosidl_typesupport_introspection_c__fetch_function__HandData__h(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const double * item =
    ((const double *)
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_const_function__HandData__h(untyped_member, index));
  double * value =
    (double *)(untyped_value);
  *value = *item;
}

void interfaces__msg__HandData__rosidl_typesupport_introspection_c__assign_function__HandData__h(
  void * untyped_member, size_t index, const void * untyped_value)
{
  double * item =
    ((double *)
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_function__HandData__h(untyped_member, index));
  const double * value =
    (const double *)(untyped_value);
  *item = *value;
}

bool interfaces__msg__HandData__rosidl_typesupport_introspection_c__resize_function__HandData__h(
  void * untyped_member, size_t size)
{
  rosidl_runtime_c__double__Sequence * member =
    (rosidl_runtime_c__double__Sequence *)(untyped_member);
  rosidl_runtime_c__double__Sequence__fini(member);
  return rosidl_runtime_c__double__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_member_array[8] = {
  {
    "index",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, index),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "middle",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, middle),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "pinky",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, pinky),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "ring",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, ring),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "thumb_yaw",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, thumb_yaw),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "thumb_pitch",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, thumb_pitch),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  },
  {
    "h",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_DOUBLE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, h),  // bytes offset in struct
    NULL,  // default value
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__size_function__HandData__h,  // size() function pointer
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_const_function__HandData__h,  // get_const(index) function pointer
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__get_function__HandData__h,  // get(index) function pointer
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__fetch_function__HandData__h,  // fetch(index, &value) function pointer
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__assign_function__HandData__h,  // assign(index, value) function pointer
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__resize_function__HandData__h  // resize(index) function pointer
  },
  {
    "hand_label",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_STRING,  // type
    0,  // upper bound of string
    NULL,  // members of sub message
    false,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__HandData, hand_label),  // bytes offset in struct
    NULL,  // default value
    NULL,  // size() function pointer
    NULL,  // get_const(index) function pointer
    NULL,  // get(index) function pointer
    NULL,  // fetch(index, &value) function pointer
    NULL,  // assign(index, value) function pointer
    NULL  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_members = {
  "interfaces__msg",  // message namespace
  "HandData",  // message name
  8,  // number of fields
  sizeof(interfaces__msg__HandData),
  interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_member_array,  // message members
  interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_init_function,  // function to initialize message memory (memory has to be allocated)
  interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_type_support_handle = {
  0,
  &interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, interfaces, msg, HandData)() {
  if (!interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_type_support_handle.typesupport_identifier) {
    interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &interfaces__msg__HandData__rosidl_typesupport_introspection_c__HandData_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

// generated from rosidl_typesupport_introspection_c/resource/idl__type_support.c.em
// with input from interfaces:msg/Hands.idl
// generated code does not contain a copyright notice

#include <stddef.h>
#include "interfaces/msg/detail/hands__rosidl_typesupport_introspection_c.h"
#include "interfaces/msg/rosidl_typesupport_introspection_c__visibility_control.h"
#include "rosidl_typesupport_introspection_c/field_types.h"
#include "rosidl_typesupport_introspection_c/identifier.h"
#include "rosidl_typesupport_introspection_c/message_introspection.h"
#include "interfaces/msg/detail/hands__functions.h"
#include "interfaces/msg/detail/hands__struct.h"


// Include directives for member types
// Member `hands`
#include "interfaces/msg/hand_data.h"
// Member `hands`
#include "interfaces/msg/detail/hand_data__rosidl_typesupport_introspection_c.h"

#ifdef __cplusplus
extern "C"
{
#endif

void interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_init_function(
  void * message_memory, enum rosidl_runtime_c__message_initialization _init)
{
  // TODO(karsten1987): initializers are not yet implemented for typesupport c
  // see https://github.com/ros2/ros2/issues/397
  (void) _init;
  interfaces__msg__Hands__init(message_memory);
}

void interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_fini_function(void * message_memory)
{
  interfaces__msg__Hands__fini(message_memory);
}

size_t interfaces__msg__Hands__rosidl_typesupport_introspection_c__size_function__Hands__hands(
  const void * untyped_member)
{
  const interfaces__msg__HandData__Sequence * member =
    (const interfaces__msg__HandData__Sequence *)(untyped_member);
  return member->size;
}

const void * interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_const_function__Hands__hands(
  const void * untyped_member, size_t index)
{
  const interfaces__msg__HandData__Sequence * member =
    (const interfaces__msg__HandData__Sequence *)(untyped_member);
  return &member->data[index];
}

void * interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_function__Hands__hands(
  void * untyped_member, size_t index)
{
  interfaces__msg__HandData__Sequence * member =
    (interfaces__msg__HandData__Sequence *)(untyped_member);
  return &member->data[index];
}

void interfaces__msg__Hands__rosidl_typesupport_introspection_c__fetch_function__Hands__hands(
  const void * untyped_member, size_t index, void * untyped_value)
{
  const interfaces__msg__HandData * item =
    ((const interfaces__msg__HandData *)
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_const_function__Hands__hands(untyped_member, index));
  interfaces__msg__HandData * value =
    (interfaces__msg__HandData *)(untyped_value);
  *value = *item;
}

void interfaces__msg__Hands__rosidl_typesupport_introspection_c__assign_function__Hands__hands(
  void * untyped_member, size_t index, const void * untyped_value)
{
  interfaces__msg__HandData * item =
    ((interfaces__msg__HandData *)
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_function__Hands__hands(untyped_member, index));
  const interfaces__msg__HandData * value =
    (const interfaces__msg__HandData *)(untyped_value);
  *item = *value;
}

bool interfaces__msg__Hands__rosidl_typesupport_introspection_c__resize_function__Hands__hands(
  void * untyped_member, size_t size)
{
  interfaces__msg__HandData__Sequence * member =
    (interfaces__msg__HandData__Sequence *)(untyped_member);
  interfaces__msg__HandData__Sequence__fini(member);
  return interfaces__msg__HandData__Sequence__init(member, size);
}

static rosidl_typesupport_introspection_c__MessageMember interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_member_array[1] = {
  {
    "hands",  // name
    rosidl_typesupport_introspection_c__ROS_TYPE_MESSAGE,  // type
    0,  // upper bound of string
    NULL,  // members of sub message (initialized later)
    true,  // is array
    0,  // array size
    false,  // is upper bound
    offsetof(interfaces__msg__Hands, hands),  // bytes offset in struct
    NULL,  // default value
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__size_function__Hands__hands,  // size() function pointer
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_const_function__Hands__hands,  // get_const(index) function pointer
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__get_function__Hands__hands,  // get(index) function pointer
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__fetch_function__Hands__hands,  // fetch(index, &value) function pointer
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__assign_function__Hands__hands,  // assign(index, value) function pointer
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__resize_function__Hands__hands  // resize(index) function pointer
  }
};

static const rosidl_typesupport_introspection_c__MessageMembers interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_members = {
  "interfaces__msg",  // message namespace
  "Hands",  // message name
  1,  // number of fields
  sizeof(interfaces__msg__Hands),
  interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_member_array,  // message members
  interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_init_function,  // function to initialize message memory (memory has to be allocated)
  interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_fini_function  // function to terminate message instance (will not free memory)
};

// this is not const since it must be initialized on first access
// since C does not allow non-integral compile-time constants
static rosidl_message_type_support_t interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_type_support_handle = {
  0,
  &interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_members,
  get_message_typesupport_handle_function,
};

ROSIDL_TYPESUPPORT_INTROSPECTION_C_EXPORT_interfaces
const rosidl_message_type_support_t *
ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, interfaces, msg, Hands)() {
  interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_member_array[0].members_ =
    ROSIDL_TYPESUPPORT_INTERFACE__MESSAGE_SYMBOL_NAME(rosidl_typesupport_introspection_c, interfaces, msg, HandData)();
  if (!interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_type_support_handle.typesupport_identifier) {
    interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_type_support_handle.typesupport_identifier =
      rosidl_typesupport_introspection_c__identifier;
  }
  return &interfaces__msg__Hands__rosidl_typesupport_introspection_c__Hands_message_type_support_handle;
}
#ifdef __cplusplus
}
#endif

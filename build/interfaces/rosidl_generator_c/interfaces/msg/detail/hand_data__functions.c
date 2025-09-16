// generated from rosidl_generator_c/resource/idl__functions.c.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice
#include "interfaces/msg/detail/hand_data__functions.h"

#include <assert.h>
#include <stdbool.h>
#include <stdlib.h>
#include <string.h>

#include "rcutils/allocator.h"


// Include directives for member types
// Member `h`
#include "rosidl_runtime_c/primitives_sequence_functions.h"
// Member `hand_label`
#include "rosidl_runtime_c/string_functions.h"

bool
interfaces__msg__HandData__init(interfaces__msg__HandData * msg)
{
  if (!msg) {
    return false;
  }
  // index
  // middle
  // pinky
  // ring
  // thumb_yaw
  // thumb_pitch
  // h
  if (!rosidl_runtime_c__double__Sequence__init(&msg->h, 0)) {
    interfaces__msg__HandData__fini(msg);
    return false;
  }
  // hand_label
  if (!rosidl_runtime_c__String__init(&msg->hand_label)) {
    interfaces__msg__HandData__fini(msg);
    return false;
  }
  return true;
}

void
interfaces__msg__HandData__fini(interfaces__msg__HandData * msg)
{
  if (!msg) {
    return;
  }
  // index
  // middle
  // pinky
  // ring
  // thumb_yaw
  // thumb_pitch
  // h
  rosidl_runtime_c__double__Sequence__fini(&msg->h);
  // hand_label
  rosidl_runtime_c__String__fini(&msg->hand_label);
}

bool
interfaces__msg__HandData__are_equal(const interfaces__msg__HandData * lhs, const interfaces__msg__HandData * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  // index
  if (lhs->index != rhs->index) {
    return false;
  }
  // middle
  if (lhs->middle != rhs->middle) {
    return false;
  }
  // pinky
  if (lhs->pinky != rhs->pinky) {
    return false;
  }
  // ring
  if (lhs->ring != rhs->ring) {
    return false;
  }
  // thumb_yaw
  if (lhs->thumb_yaw != rhs->thumb_yaw) {
    return false;
  }
  // thumb_pitch
  if (lhs->thumb_pitch != rhs->thumb_pitch) {
    return false;
  }
  // h
  if (!rosidl_runtime_c__double__Sequence__are_equal(
      &(lhs->h), &(rhs->h)))
  {
    return false;
  }
  // hand_label
  if (!rosidl_runtime_c__String__are_equal(
      &(lhs->hand_label), &(rhs->hand_label)))
  {
    return false;
  }
  return true;
}

bool
interfaces__msg__HandData__copy(
  const interfaces__msg__HandData * input,
  interfaces__msg__HandData * output)
{
  if (!input || !output) {
    return false;
  }
  // index
  output->index = input->index;
  // middle
  output->middle = input->middle;
  // pinky
  output->pinky = input->pinky;
  // ring
  output->ring = input->ring;
  // thumb_yaw
  output->thumb_yaw = input->thumb_yaw;
  // thumb_pitch
  output->thumb_pitch = input->thumb_pitch;
  // h
  if (!rosidl_runtime_c__double__Sequence__copy(
      &(input->h), &(output->h)))
  {
    return false;
  }
  // hand_label
  if (!rosidl_runtime_c__String__copy(
      &(input->hand_label), &(output->hand_label)))
  {
    return false;
  }
  return true;
}

interfaces__msg__HandData *
interfaces__msg__HandData__create()
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__HandData * msg = (interfaces__msg__HandData *)allocator.allocate(sizeof(interfaces__msg__HandData), allocator.state);
  if (!msg) {
    return NULL;
  }
  memset(msg, 0, sizeof(interfaces__msg__HandData));
  bool success = interfaces__msg__HandData__init(msg);
  if (!success) {
    allocator.deallocate(msg, allocator.state);
    return NULL;
  }
  return msg;
}

void
interfaces__msg__HandData__destroy(interfaces__msg__HandData * msg)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (msg) {
    interfaces__msg__HandData__fini(msg);
  }
  allocator.deallocate(msg, allocator.state);
}


bool
interfaces__msg__HandData__Sequence__init(interfaces__msg__HandData__Sequence * array, size_t size)
{
  if (!array) {
    return false;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__HandData * data = NULL;

  if (size) {
    data = (interfaces__msg__HandData *)allocator.zero_allocate(size, sizeof(interfaces__msg__HandData), allocator.state);
    if (!data) {
      return false;
    }
    // initialize all array elements
    size_t i;
    for (i = 0; i < size; ++i) {
      bool success = interfaces__msg__HandData__init(&data[i]);
      if (!success) {
        break;
      }
    }
    if (i < size) {
      // if initialization failed finalize the already initialized array elements
      for (; i > 0; --i) {
        interfaces__msg__HandData__fini(&data[i - 1]);
      }
      allocator.deallocate(data, allocator.state);
      return false;
    }
  }
  array->data = data;
  array->size = size;
  array->capacity = size;
  return true;
}

void
interfaces__msg__HandData__Sequence__fini(interfaces__msg__HandData__Sequence * array)
{
  if (!array) {
    return;
  }
  rcutils_allocator_t allocator = rcutils_get_default_allocator();

  if (array->data) {
    // ensure that data and capacity values are consistent
    assert(array->capacity > 0);
    // finalize all array elements
    for (size_t i = 0; i < array->capacity; ++i) {
      interfaces__msg__HandData__fini(&array->data[i]);
    }
    allocator.deallocate(array->data, allocator.state);
    array->data = NULL;
    array->size = 0;
    array->capacity = 0;
  } else {
    // ensure that data, size, and capacity values are consistent
    assert(0 == array->size);
    assert(0 == array->capacity);
  }
}

interfaces__msg__HandData__Sequence *
interfaces__msg__HandData__Sequence__create(size_t size)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  interfaces__msg__HandData__Sequence * array = (interfaces__msg__HandData__Sequence *)allocator.allocate(sizeof(interfaces__msg__HandData__Sequence), allocator.state);
  if (!array) {
    return NULL;
  }
  bool success = interfaces__msg__HandData__Sequence__init(array, size);
  if (!success) {
    allocator.deallocate(array, allocator.state);
    return NULL;
  }
  return array;
}

void
interfaces__msg__HandData__Sequence__destroy(interfaces__msg__HandData__Sequence * array)
{
  rcutils_allocator_t allocator = rcutils_get_default_allocator();
  if (array) {
    interfaces__msg__HandData__Sequence__fini(array);
  }
  allocator.deallocate(array, allocator.state);
}

bool
interfaces__msg__HandData__Sequence__are_equal(const interfaces__msg__HandData__Sequence * lhs, const interfaces__msg__HandData__Sequence * rhs)
{
  if (!lhs || !rhs) {
    return false;
  }
  if (lhs->size != rhs->size) {
    return false;
  }
  for (size_t i = 0; i < lhs->size; ++i) {
    if (!interfaces__msg__HandData__are_equal(&(lhs->data[i]), &(rhs->data[i]))) {
      return false;
    }
  }
  return true;
}

bool
interfaces__msg__HandData__Sequence__copy(
  const interfaces__msg__HandData__Sequence * input,
  interfaces__msg__HandData__Sequence * output)
{
  if (!input || !output) {
    return false;
  }
  if (output->capacity < input->size) {
    const size_t allocation_size =
      input->size * sizeof(interfaces__msg__HandData);
    rcutils_allocator_t allocator = rcutils_get_default_allocator();
    interfaces__msg__HandData * data =
      (interfaces__msg__HandData *)allocator.reallocate(
      output->data, allocation_size, allocator.state);
    if (!data) {
      return false;
    }
    // If reallocation succeeded, memory may or may not have been moved
    // to fulfill the allocation request, invalidating output->data.
    output->data = data;
    for (size_t i = output->capacity; i < input->size; ++i) {
      if (!interfaces__msg__HandData__init(&output->data[i])) {
        // If initialization of any new item fails, roll back
        // all previously initialized items. Existing items
        // in output are to be left unmodified.
        for (; i-- > output->capacity; ) {
          interfaces__msg__HandData__fini(&output->data[i]);
        }
        return false;
      }
    }
    output->capacity = input->size;
  }
  output->size = input->size;
  for (size_t i = 0; i < input->size; ++i) {
    if (!interfaces__msg__HandData__copy(
        &(input->data[i]), &(output->data[i])))
    {
      return false;
    }
  }
  return true;
}

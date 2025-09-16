// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from interfaces:msg/Hands.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HANDS__STRUCT_HPP_
#define INTERFACES__MSG__DETAIL__HANDS__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


// Include directives for member types
// Member 'hands'
#include "interfaces/msg/detail/hand_data__struct.hpp"

#ifndef _WIN32
# define DEPRECATED__interfaces__msg__Hands __attribute__((deprecated))
#else
# define DEPRECATED__interfaces__msg__Hands __declspec(deprecated)
#endif

namespace interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct Hands_
{
  using Type = Hands_<ContainerAllocator>;

  explicit Hands_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_init;
  }

  explicit Hands_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    (void)_init;
    (void)_alloc;
  }

  // field types and members
  using _hands_type =
    std::vector<interfaces::msg::HandData_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<interfaces::msg::HandData_<ContainerAllocator>>>;
  _hands_type hands;

  // setters for named parameter idiom
  Type & set__hands(
    const std::vector<interfaces::msg::HandData_<ContainerAllocator>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<interfaces::msg::HandData_<ContainerAllocator>>> & _arg)
  {
    this->hands = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    interfaces::msg::Hands_<ContainerAllocator> *;
  using ConstRawPtr =
    const interfaces::msg::Hands_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<interfaces::msg::Hands_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<interfaces::msg::Hands_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::Hands_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::Hands_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::Hands_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::Hands_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<interfaces::msg::Hands_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<interfaces::msg::Hands_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__interfaces__msg__Hands
    std::shared_ptr<interfaces::msg::Hands_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__interfaces__msg__Hands
    std::shared_ptr<interfaces::msg::Hands_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const Hands_ & other) const
  {
    if (this->hands != other.hands) {
      return false;
    }
    return true;
  }
  bool operator!=(const Hands_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct Hands_

// alias to use template instance with default allocator
using Hands =
  interfaces::msg::Hands_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__HANDS__STRUCT_HPP_

// generated from rosidl_generator_cpp/resource/idl__struct.hpp.em
// with input from interfaces:msg/HandData.idl
// generated code does not contain a copyright notice

#ifndef INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_HPP_
#define INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_HPP_

#include <algorithm>
#include <array>
#include <memory>
#include <string>
#include <vector>

#include "rosidl_runtime_cpp/bounded_vector.hpp"
#include "rosidl_runtime_cpp/message_initialization.hpp"


#ifndef _WIN32
# define DEPRECATED__interfaces__msg__HandData __attribute__((deprecated))
#else
# define DEPRECATED__interfaces__msg__HandData __declspec(deprecated)
#endif

namespace interfaces
{

namespace msg
{

// message struct
template<class ContainerAllocator>
struct HandData_
{
  using Type = HandData_<ContainerAllocator>;

  explicit HandData_(rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->index = 0.0;
      this->middle = 0.0;
      this->pinky = 0.0;
      this->ring = 0.0;
      this->thumb_yaw = 0.0;
      this->thumb_pitch = 0.0;
      this->hand_label = "";
    }
  }

  explicit HandData_(const ContainerAllocator & _alloc, rosidl_runtime_cpp::MessageInitialization _init = rosidl_runtime_cpp::MessageInitialization::ALL)
  : hand_label(_alloc)
  {
    if (rosidl_runtime_cpp::MessageInitialization::ALL == _init ||
      rosidl_runtime_cpp::MessageInitialization::ZERO == _init)
    {
      this->index = 0.0;
      this->middle = 0.0;
      this->pinky = 0.0;
      this->ring = 0.0;
      this->thumb_yaw = 0.0;
      this->thumb_pitch = 0.0;
      this->hand_label = "";
    }
  }

  // field types and members
  using _index_type =
    double;
  _index_type index;
  using _middle_type =
    double;
  _middle_type middle;
  using _pinky_type =
    double;
  _pinky_type pinky;
  using _ring_type =
    double;
  _ring_type ring;
  using _thumb_yaw_type =
    double;
  _thumb_yaw_type thumb_yaw;
  using _thumb_pitch_type =
    double;
  _thumb_pitch_type thumb_pitch;
  using _h_type =
    std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>>;
  _h_type h;
  using _hand_label_type =
    std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>>;
  _hand_label_type hand_label;

  // setters for named parameter idiom
  Type & set__index(
    const double & _arg)
  {
    this->index = _arg;
    return *this;
  }
  Type & set__middle(
    const double & _arg)
  {
    this->middle = _arg;
    return *this;
  }
  Type & set__pinky(
    const double & _arg)
  {
    this->pinky = _arg;
    return *this;
  }
  Type & set__ring(
    const double & _arg)
  {
    this->ring = _arg;
    return *this;
  }
  Type & set__thumb_yaw(
    const double & _arg)
  {
    this->thumb_yaw = _arg;
    return *this;
  }
  Type & set__thumb_pitch(
    const double & _arg)
  {
    this->thumb_pitch = _arg;
    return *this;
  }
  Type & set__h(
    const std::vector<double, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<double>> & _arg)
  {
    this->h = _arg;
    return *this;
  }
  Type & set__hand_label(
    const std::basic_string<char, std::char_traits<char>, typename std::allocator_traits<ContainerAllocator>::template rebind_alloc<char>> & _arg)
  {
    this->hand_label = _arg;
    return *this;
  }

  // constant declarations

  // pointer types
  using RawPtr =
    interfaces::msg::HandData_<ContainerAllocator> *;
  using ConstRawPtr =
    const interfaces::msg::HandData_<ContainerAllocator> *;
  using SharedPtr =
    std::shared_ptr<interfaces::msg::HandData_<ContainerAllocator>>;
  using ConstSharedPtr =
    std::shared_ptr<interfaces::msg::HandData_<ContainerAllocator> const>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::HandData_<ContainerAllocator>>>
  using UniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::HandData_<ContainerAllocator>, Deleter>;

  using UniquePtr = UniquePtrWithDeleter<>;

  template<typename Deleter = std::default_delete<
      interfaces::msg::HandData_<ContainerAllocator>>>
  using ConstUniquePtrWithDeleter =
    std::unique_ptr<interfaces::msg::HandData_<ContainerAllocator> const, Deleter>;
  using ConstUniquePtr = ConstUniquePtrWithDeleter<>;

  using WeakPtr =
    std::weak_ptr<interfaces::msg::HandData_<ContainerAllocator>>;
  using ConstWeakPtr =
    std::weak_ptr<interfaces::msg::HandData_<ContainerAllocator> const>;

  // pointer types similar to ROS 1, use SharedPtr / ConstSharedPtr instead
  // NOTE: Can't use 'using' here because GNU C++ can't parse attributes properly
  typedef DEPRECATED__interfaces__msg__HandData
    std::shared_ptr<interfaces::msg::HandData_<ContainerAllocator>>
    Ptr;
  typedef DEPRECATED__interfaces__msg__HandData
    std::shared_ptr<interfaces::msg::HandData_<ContainerAllocator> const>
    ConstPtr;

  // comparison operators
  bool operator==(const HandData_ & other) const
  {
    if (this->index != other.index) {
      return false;
    }
    if (this->middle != other.middle) {
      return false;
    }
    if (this->pinky != other.pinky) {
      return false;
    }
    if (this->ring != other.ring) {
      return false;
    }
    if (this->thumb_yaw != other.thumb_yaw) {
      return false;
    }
    if (this->thumb_pitch != other.thumb_pitch) {
      return false;
    }
    if (this->h != other.h) {
      return false;
    }
    if (this->hand_label != other.hand_label) {
      return false;
    }
    return true;
  }
  bool operator!=(const HandData_ & other) const
  {
    return !this->operator==(other);
  }
};  // struct HandData_

// alias to use template instance with default allocator
using HandData =
  interfaces::msg::HandData_<std::allocator<void>>;

// constant definitions

}  // namespace msg

}  // namespace interfaces

#endif  // INTERFACES__MSG__DETAIL__HAND_DATA__STRUCT_HPP_

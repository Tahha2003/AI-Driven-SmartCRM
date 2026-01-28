import { useEffect, useState } from 'react'
import { crmService } from '../services/crmService'
import { Plus, CheckCircle, Circle, Clock, AlertCircle } from 'lucide-react'
import toast from 'react-hot-toast'
import TaskModal from '../components/TaskModal'

const Tasks = () => {
  const [tasks, setTasks] = useState([])
  const [loading, setLoading] = useState(true)
  const [filter, setFilter] = useState('all')
  const [isModalOpen, setIsModalOpen] = useState(false)
  const [selectedTask, setSelectedTask] = useState(null)

  useEffect(() => {
    loadTasks()
  }, [])

  const loadTasks = async () => {
    try {
      const data = await crmService.getTasks()
      setTasks(data)
    } catch (error) {
      toast.error('Failed to load tasks')
    } finally {
      setLoading(false)
    }
  }

  const handleComplete = async (task) => {
    try {
      await crmService.updateTask(task.id, { is_completed: true, status: 'completed' })
      toast.success('Task completed!')
      loadTasks()
    } catch (error) {
      toast.error('Failed to update task')
    }
  }

  const handleEdit = (task) => {
    setSelectedTask(task)
    setIsModalOpen(true)
  }

  const handleModalClose = () => {
    setIsModalOpen(false)
    setSelectedTask(null)
    loadTasks()
  }

  const filteredTasks = tasks.filter((task) => {
    if (filter === 'completed') return task.is_completed
    if (filter === 'pending') return !task.is_completed && task.status === 'pending'
    if (filter === 'in_progress') return task.status === 'in_progress'
    return true
  })

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'urgent':
        return 'bg-red-100 text-red-800'
      case 'high':
        return 'bg-orange-100 text-orange-800'
      case 'medium':
        return 'bg-yellow-100 text-yellow-800'
      case 'low':
        return 'bg-green-100 text-green-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  const isOverdue = (dueDate) => {
    if (!dueDate) return false
    return new Date(dueDate) < new Date() && !tasks.find((t) => t.id === tasks.find((t) => t.due_date === dueDate)?.id)?.is_completed
  }

  if (loading) {
    return <div className="text-center py-12">Loading tasks...</div>
  }

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Tasks</h1>
          <p className="mt-1 text-sm text-gray-600">Manage your follow-ups and tasks</p>
        </div>
        <button
          onClick={() => setIsModalOpen(true)}
          className="flex items-center px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700"
        >
          <Plus className="h-5 w-5 mr-2" />
          Add Task
        </button>
      </div>

      {/* Filters */}
      <div className="bg-white rounded-lg shadow p-4">
        <div className="flex space-x-2">
          {['all', 'pending', 'in_progress', 'completed'].map((f) => (
            <button
              key={f}
              onClick={() => setFilter(f)}
              className={`px-4 py-2 rounded-lg text-sm font-medium ${
                filter === f
                  ? 'bg-primary-600 text-white'
                  : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
              }`}
            >
              {f.charAt(0).toUpperCase() + f.slice(1).replace('_', ' ')}
            </button>
          ))}
        </div>
      </div>

      {/* Tasks List */}
      <div className="space-y-4">
        {filteredTasks.length === 0 ? (
          <div className="text-center py-12 text-gray-500">No tasks found</div>
        ) : (
          filteredTasks.map((task) => (
            <div
              key={task.id}
              className="bg-white rounded-lg shadow p-6 hover:shadow-md transition-shadow"
            >
              <div className="flex items-start justify-between">
                <div className="flex items-start space-x-4 flex-1">
                  <button
                    onClick={() => handleComplete(task)}
                    className="mt-1"
                    disabled={task.is_completed}
                  >
                    {task.is_completed ? (
                      <CheckCircle className="h-6 w-6 text-green-600" />
                    ) : (
                      <Circle className="h-6 w-6 text-gray-400 hover:text-green-600" />
                    )}
                  </button>
                  <div className="flex-1">
                    <h3
                      className={`text-lg font-semibold ${
                        task.is_completed ? 'line-through text-gray-500' : 'text-gray-900'
                      }`}
                    >
                      {task.title}
                    </h3>
                    {task.description && (
                      <p className="mt-1 text-sm text-gray-600">{task.description}</p>
                    )}
                    <div className="flex items-center space-x-4 mt-3">
                      <span
                        className={`px-2 py-1 text-xs font-semibold rounded-full ${getPriorityColor(
                          task.priority
                        )}`}
                      >
                        {task.priority}
                      </span>
                      <span className="text-xs text-gray-500">{task.status}</span>
                      {task.due_date && (
                        <div className="flex items-center text-xs">
                          {isOverdue(task.due_date) ? (
                            <>
                              <AlertCircle className="h-4 w-4 text-red-600 mr-1" />
                              <span className="text-red-600">Overdue</span>
                            </>
                          ) : (
                            <>
                              <Clock className="h-4 w-4 text-gray-400 mr-1" />
                              <span className="text-gray-500">
                                Due: {new Date(task.due_date).toLocaleDateString()}
                              </span>
                            </>
                          )}
                        </div>
                      )}
                    </div>
                  </div>
                </div>
                <button
                  onClick={() => handleEdit(task)}
                  className="ml-4 text-gray-400 hover:text-primary-600"
                >
                  Edit
                </button>
              </div>
            </div>
          ))
        )}
      </div>

      <TaskModal isOpen={isModalOpen} onClose={handleModalClose} task={selectedTask} />
    </div>
  )
}

export default Tasks

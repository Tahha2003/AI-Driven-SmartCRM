import { useEffect, useState } from 'react'
import { crmService } from '../services/crmService'
import { Users, UserPlus, DollarSign, TrendingUp, AlertTriangle, Star } from 'lucide-react'
import { Link, useNavigate } from 'react-router-dom'
import toast from 'react-hot-toast'
import LeadModal from '../components/LeadModal'
import CustomerModal from '../components/CustomerModal'

const defaultStats = {
  customers: { total: 0, active: 0, inactive: 0 },
  leads: { total: 0, converted: 0, conversion_rate: 0 },
  revenue: { total_expected: 0, closed: 0, monthly: 0 },
  lead_sources: {},
  pipeline_stages: {},
  tasks: { total: 0, completed: 0, pending: 0 },
  ai_insights: { high_risk_customers: 0, high_score_leads: 0 },
}

const Dashboard = () => {
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)
  const [loadError, setLoadError] = useState(false)
  const [isLeadModalOpen, setIsLeadModalOpen] = useState(false)
  const [isCustomerModalOpen, setIsCustomerModalOpen] = useState(false)
  const navigate = useNavigate()

  useEffect(() => {
    loadDashboardStats()
  }, [])

  const loadDashboardStats = async () => {
    try {
      const data = await crmService.getDashboardStats()
      setStats(data)
      setLoadError(false)
    } catch (error) {
      setLoadError(true)
      setStats(defaultStats)
      toast.error('Failed to load dashboard stats. Showing empty data.')
    } finally {
      setLoading(false)
    }
  }

  const handleLeadModalClose = () => {
    setIsLeadModalOpen(false)
    // Refresh stats after adding a lead
    loadDashboardStats()
  }

  const handleCustomerModalClose = () => {
    setIsCustomerModalOpen(false)
    // Refresh stats after adding a customer
    loadDashboardStats()
  }

  if (loading) {
    return <div className="text-center py-12">Loading...</div>
  }

  const displayStats = stats || defaultStats

  const statCards = [
    {
      title: 'Total Customers',
      value: displayStats.customers.total,
      subtitle: `${displayStats.customers.active} active`,
      icon: Users,
      color: 'blue',
      link: '/customers',
    },
    {
      title: 'Total Leads',
      value: displayStats.leads.total,
      subtitle: `${displayStats.leads.conversion_rate}% conversion rate`,
      icon: UserPlus,
      color: 'green',
      link: '/leads',
    },
    {
      title: 'Monthly Revenue',
      value: `$${displayStats.revenue.monthly.toLocaleString()}`,
      subtitle: `$${displayStats.revenue.closed.toLocaleString()} closed`,
      icon: DollarSign,
      color: 'purple',
      link: '/analytics',
    },
    {
      title: 'Pipeline Value',
      value: `$${displayStats.revenue.total_expected.toLocaleString()}`,
      subtitle: `${Object.keys(displayStats.pipeline_stages || {}).length} stages`,
      icon: TrendingUp,
      color: 'orange',
      link: '/pipeline',
    },
  ]

  return (
    <div className="space-y-6">
      <div className="flex justify-between items-start">
        <div>
          <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
          <p className="mt-1 text-sm text-gray-600">Welcome back! Here's your CRM overview.</p>
        </div>
        {loadError && (
          <button
            onClick={() => { setLoading(true); loadDashboardStats(); }}
            className="px-4 py-2 text-sm font-medium text-primary-600 hover:bg-primary-50 rounded-lg"
          >
            Retry
          </button>
        )}
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 gap-6 sm:grid-cols-2 lg:grid-cols-4">
        {statCards.map((stat) => {
          const Icon = stat.icon
          return (
            <Link
              key={stat.title}
              to={stat.link}
              className="bg-white rounded-lg shadow p-6 hover:shadow-md transition-shadow"
            >
              <div className="flex items-center">
                <div className={`p-3 rounded-lg bg-${stat.color}-100`}>
                  <Icon className={`h-6 w-6 text-${stat.color}-600`} />
                </div>
                <div className="ml-4 flex-1">
                  <p className="text-sm font-medium text-gray-600">{stat.title}</p>
                  <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                  <p className="text-xs text-gray-500 mt-1">{stat.subtitle}</p>
                </div>
              </div>
            </Link>
          )
        })}
      </div>

      {/* AI Insights */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center">
          <Star className="h-5 w-5 text-yellow-500 mr-2" />
          AI Insights
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="flex items-center p-4 bg-yellow-50 rounded-lg">
            <AlertTriangle className="h-8 w-8 text-yellow-600 mr-4" />
            <div>
              <p className="text-sm font-medium text-gray-600">High Risk Customers</p>
              <p className="text-2xl font-bold text-gray-900">{displayStats.ai_insights.high_risk_customers}</p>
            </div>
          </div>
          <div className="flex items-center p-4 bg-green-50 rounded-lg">
            <Star className="h-8 w-8 text-green-600 mr-4" />
            <div>
              <p className="text-sm font-medium text-gray-600">High Score Leads</p>
              <p className="text-2xl font-bold text-gray-900">{displayStats.ai_insights.high_score_leads}</p>
            </div>
          </div>
        </div>
      </div>

      {/* Quick Actions */}
      <div className="bg-white rounded-lg shadow p-6">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <button
            onClick={() => setIsLeadModalOpen(true)}
            className="flex items-center justify-center px-4 py-3 border-2 border-dashed border-gray-300 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition-colors"
          >
            <UserPlus className="h-5 w-5 text-gray-400 mr-2" />
            <span className="text-sm font-medium text-gray-700">Add New Lead</span>
          </button>
          <button
            onClick={() => setIsCustomerModalOpen(true)}
            className="flex items-center justify-center px-4 py-3 border-2 border-dashed border-gray-300 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition-colors"
          >
            <Users className="h-5 w-5 text-gray-400 mr-2" />
            <span className="text-sm font-medium text-gray-700">Add New Customer</span>
          </button>
          <Link
            to="/pipeline"
            className="flex items-center justify-center px-4 py-3 border-2 border-dashed border-gray-300 rounded-lg hover:border-primary-500 hover:bg-primary-50 transition-colors"
          >
            <TrendingUp className="h-5 w-5 text-gray-400 mr-2" />
            <span className="text-sm font-medium text-gray-700">View Pipeline</span>
          </Link>
        </div>
      </div>

      {/* Modals */}
      <LeadModal isOpen={isLeadModalOpen} onClose={handleLeadModalClose} lead={null} />
      <CustomerModal isOpen={isCustomerModalOpen} onClose={handleCustomerModalClose} customer={null} />
    </div>
  )
}

export default Dashboard

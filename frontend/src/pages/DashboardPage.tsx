import { Grid, Text, Title } from '@mantine/core';
import { useQuery } from '@tanstack/react-query';

import { api } from '../api/client';
import { StateView } from '../components/StateView';

export function DashboardPage() {
  const customers = useQuery({ queryKey: ['customers'], queryFn: api.customers });
  const machines = useQuery({ queryKey: ['machines'], queryFn: api.machines });
  const interventions = useQuery({ queryKey: ['interventions'], queryFn: api.interventions });
  const approvals = useQuery({ queryKey: ['approvals'], queryFn: api.approvals });

  return (
    <>
      <div className="pageHeader">
        <div>
          <Title order={2}>Dashboard</Title>
          <Text c="dimmed">Live MVP snapshot for service operations.</Text>
        </div>
      </div>
      <StateView
        isLoading={customers.isLoading || machines.isLoading || interventions.isLoading || approvals.isLoading}
        error={customers.error || machines.error || interventions.error || approvals.error}
      >
        <Grid>
          <Grid.Col span={{ base: 12, sm: 6, md: 3 }}>
            <div className="metric">
              <Text c="dimmed">Customers</Text>
              <Title>{customers.data?.length ?? 0}</Title>
            </div>
          </Grid.Col>
          <Grid.Col span={{ base: 12, sm: 6, md: 3 }}>
            <div className="metric">
              <Text c="dimmed">Machines</Text>
              <Title>{machines.data?.length ?? 0}</Title>
            </div>
          </Grid.Col>
          <Grid.Col span={{ base: 12, sm: 6, md: 3 }}>
            <div className="metric">
              <Text c="dimmed">Interventions</Text>
              <Title>{interventions.data?.length ?? 0}</Title>
            </div>
          </Grid.Col>
          <Grid.Col span={{ base: 12, sm: 6, md: 3 }}>
            <div className="metric">
              <Text c="dimmed">Pending approvals</Text>
              <Title>{approvals.data?.filter((item) => item.status === 'pending').length ?? 0}</Title>
            </div>
          </Grid.Col>
        </Grid>
      </StateView>
    </>
  );
}
